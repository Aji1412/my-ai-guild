#!/usr/bin/env python3
"""Local Python + OpenCV 3D Visual QA diagnostic generator for Fairy Tail `gray`.

Generates at most 2 compact composite images per modeling round:
  1) --out       (e.g., diag_diff.png): B/W contour compare, diff heatmap,
                 auto-zoomed highest-diff problem ROI (before/after/diff),
                 and quantitative metrics (MAE, Diff%, Edge IoU).
  2) --out-views (optional, e.g., diag_4views.png): 2x2 grid of
                 Front / 45 deg / Side / Back aligned renders.

Also enforces the deterministic stop-gate (max 3 rounds; stop if 2 consecutive
rounds show no meaningful improvement).
"""
import argparse
import json
import os
import sys

import cv2
import numpy as np


MAX_ROUNDS = 3
STALL_ROUNDS = 2
MIN_MAE_IMPROVE_RATIO = 0.02
MIN_IOU_IMPROVE = 0.01


def _load_bgr(path, size):
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Failed to read image: {path}")
    w, h = size
    if img.shape[1] != w or img.shape[0] != h:
        img = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
    return img


def _bw_contours(bgr, low=60, high=150):
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(blur, low, high)
    # Slightly thicken for crisp readability in downscaled diagnostic boards
    edges = cv2.dilate(edges, np.ones((2, 2), np.uint8), iterations=1)
    return edges


def _put_label(img, text, org=(10, 24), color=(213, 232, 242), scale=0.52):
    cv2.putText(img, text, org, cv2.FONT_HERSHEY_SIMPLEX, scale, (12, 14, 18), 3, cv2.LINE_AA)
    cv2.putText(img, text, org, cv2.FONT_HERSHEY_SIMPLEX, scale, color, 1, cv2.LINE_AA)


def _fit_tile(img, tw, th, pad_color=(16, 18, 22)):
    """Resize preserving aspect ratio and center inside (tw, th) so shapes never distort."""
    ih, iw = img.shape[:2]
    scale = min(tw / max(iw, 1), th / max(ih, 1))
    nw = max(1, int(round(iw * scale)))
    nh = max(1, int(round(ih * scale)))
    interp = cv2.INTER_AREA if scale < 1.0 else cv2.INTER_NEAREST
    resized = cv2.resize(img, (nw, nh), interpolation=interp)
    canvas = np.full((th, tw, 3), pad_color, dtype=np.uint8)
    ox = (tw - nw) // 2
    oy = (th - nh) // 2
    canvas[oy:oy + nh, ox:ox + nw] = resized
    return canvas


def _find_problem_roi(diff_gray, win_frac=0.34):
    h, w = diff_gray.shape[:2]
    rw = max(48, int(w * win_frac))
    rh = max(48, int(h * win_frac))
    # Integral image via boxFilter locates peak difference region fast in O(W*H)
    blur = cv2.boxFilter(diff_gray.astype(np.float32), -1, (rw, rh), normalize=True)
    # Restrict search centers so box stays inside image bounds
    my, mx = rh // 2, rw // 2
    sub = blur[my:max(my + 1, h - my), mx:max(mx + 1, w - mx)]
    _, max_val, _, max_loc = cv2.minMaxLoc(sub)
    cy = max_loc[1] + my
    cx = max_loc[0] + mx
    x0 = max(0, min(w - rw, cx - rw // 2))
    y0 = max(0, min(h - rh, cy - rh // 2))
    return x0, y0, rw, rh, float(max_val)


def _edge_iou(e1, e2):
    # Tolerate 1px shift with tiny dilation for fairer geometric contour comparison
    k = np.ones((3, 3), np.uint8)
    d1 = cv2.dilate(e1, k, iterations=1) > 0
    d2 = cv2.dilate(e2, k, iterations=1) > 0
    union = int(np.logical_or(d1, d2).sum())
    if union == 0:
        return 1.0
    inter = int(np.logical_and(e1 > 0, d2).sum() + np.logical_and(e2 > 0, d1).sum()) / 2.0
    return float(min(1.0, inter / union))


def build_diagnostic_board(ref_bgr, cur_bgr, out_path, diff_thr=18, iter_num=None, ref_label="REF / BEFORE", cur_label="CUR / AFTER"):
    h, w = cur_bgr.shape[:2]
    diff_abs = cv2.absdiff(ref_bgr, cur_bgr)
    diff_gray = cv2.cvtColor(diff_abs, cv2.COLOR_BGR2GRAY)

    mae = float(diff_gray.mean())
    rmse = float(np.sqrt(np.mean(diff_gray.astype(np.float32) ** 2)))
    diff_pct = float((diff_gray > diff_thr).mean() * 100.0)

    e_ref = _bw_contours(ref_bgr)
    e_cur = _bw_contours(cur_bgr)
    edge_iou = _edge_iou(e_ref, e_cur)

    # Top-Left: Side-by-side B/W contours (aspect-preserving, white lines on black)
    bw_l = _fit_tile(cv2.cvtColor(e_ref, cv2.COLOR_GRAY2BGR), w // 2, h, pad_color=(0, 0, 0))
    bw_r = _fit_tile(cv2.cvtColor(e_cur, cv2.COLOR_GRAY2BGR), w - w // 2, h, pad_color=(0, 0, 0))
    _put_label(bw_l, f"B/W {ref_label}", (8, 22), (240, 230, 220), 0.44)
    _put_label(bw_r, f"B/W {cur_label}", (8, 22), (180, 240, 150), 0.44)
    panel_bw = np.hstack([bw_l, bw_r])
    cv2.line(panel_bw, (w // 2, 0), (w // 2, h), (90, 110, 130), 2)

    # Top-Right: Color difference heatmap over grayscale current render
    norm_diff = np.clip(diff_gray.astype(np.float32) * (255.0 / max(60.0, float(diff_gray.max()) or 1.0)), 0, 255).astype(np.uint8)
    heat = cv2.applyColorMap(norm_diff, cv2.COLORMAP_INFERNO)
    gray_bg = cv2.cvtColor(cv2.cvtColor(cur_bgr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    panel_heat = cv2.addWeighted(gray_bg, 0.32, heat, 0.68, 0)
    x0, y0, rw, rh, roi_mean = _find_problem_roi(diff_gray)
    cv2.rectangle(panel_heat, (x0, y0), (x0 + rw, y0 + rh), (60, 255, 255), 2)
    _put_label(panel_heat, f"HEATMAP | MAE={mae:.2f} Diff={diff_pct:.1f}% EdgeIoU={edge_iou:.3f}", (8, 22), (110, 220, 255), 0.44)

    # Bottom-Left: Color contour overlay (Red=REF missing, Cyan=CUR extra, White=Match)
    overlay = np.zeros_like(cur_bgr)
    m_ref = e_ref > 0
    m_cur = e_cur > 0
    overlay[m_ref] = (70, 70, 255)      # BGR red: missing from cur
    overlay[m_cur] = (255, 200, 70)     # BGR cyan: extra in cur
    overlay[np.logical_and(m_ref, m_cur)] = (235, 235, 235)
    cv2.rectangle(overlay, (x0, y0), (x0 + rw, y0 + rh), (60, 255, 255), 1)
    _put_label(overlay, "CONTOUR DIFF (White=OK, Red=REF, Cyan=CUR)", (8, 22), (213, 232, 242), 0.42)

    # Bottom-Right: Aspect-preserving zoomed problem area comparison (REF | CUR | DIFF)
    zw = w // 3
    zw_last = w - zw * 2
    crop_ref = _fit_tile(ref_bgr[y0:y0 + rh, x0:x0 + rw], zw, h, pad_color=(16, 18, 22))
    crop_cur = _fit_tile(cur_bgr[y0:y0 + rh, x0:x0 + rw], zw, h, pad_color=(16, 18, 22))
    crop_heat = _fit_tile(heat[y0:y0 + rh, x0:x0 + rw], zw_last, h, pad_color=(10, 10, 14))
    _put_label(crop_ref, "ZOOM REF", (6, 22), (160, 160, 255), 0.42)
    _put_label(crop_cur, "ZOOM CUR", (6, 22), (160, 255, 190), 0.42)
    _put_label(crop_heat, f"ROI={roi_mean:.1f}", (6, 22), (110, 225, 255), 0.42)
    panel_zoom = np.hstack([crop_ref, crop_cur, crop_heat])
    cv2.line(panel_zoom, (zw, 0), (zw, h), (90, 110, 130), 2)
    cv2.line(panel_zoom, (zw * 2, 0), (zw * 2, h), (90, 110, 130), 2)

    top_row = np.hstack([panel_bw, panel_heat])
    bot_row = np.hstack([overlay, panel_zoom])
    board = np.vstack([top_row, bot_row])

    # Compact title strip
    bar_h = 34
    bar = np.full((bar_h, board.shape[1], 3), (18, 22, 28), dtype=np.uint8)
    hdr = f"GRAY 3D VISUAL QA" + (f" · ROUND {iter_num}/{MAX_ROUNDS}" if iter_num is not None else "")
    hdr += f"   |   MAE: {mae:.2f}   RMSE: {rmse:.2f}   Changed>{diff_thr}: {diff_pct:.1f}%   EdgeIoU: {edge_iou:.3f}   ROI({x0},{y0},{rw}x{rh})"
    _put_label(bar, hdr, (12, 22), (95, 195, 245), 0.48)
    final = np.vstack([bar, board])

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cv2.imwrite(out_path, final)
    return {
        "mae": round(mae, 4),
        "rmse": round(rmse, 4),
        "diff_pct": round(diff_pct, 3),
        "edge_iou": round(edge_iou, 4),
        "roi": [x0, y0, rw, rh],
        "roi_mean_diff": round(roi_mean, 3),
        "out": os.path.abspath(out_path),
    }


def build_4view_sheet(paths, out_path, tile_size=(480, 270)):
    labels = ["FRONT (0 deg)", "3/4 (45 deg)", "SIDE (90 deg)", "BACK (180 deg)"]
    tiles = []
    for p, lbl in zip(paths, labels):
        img = _load_bgr(p, tile_size)
        _put_label(img, lbl, (10, 24), (110, 210, 245), 0.52)
        tiles.append(img)
    top = np.hstack([tiles[0], tiles[1]])
    bot = np.hstack([tiles[2], tiles[3]])
    sheet = np.vstack([top, bot])
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cv2.imwrite(out_path, sheet)
    return os.path.abspath(out_path)


def update_qa_state(state_path, metrics, iter_num=None):
    hist = []
    if state_path and os.path.exists(state_path):
        with open(state_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            hist = data.get("history", [])

    rnd = iter_num if iter_num is not None else (len(hist) + 1)
    improved = True
    if hist:
        prev = hist[-1]
        mae_gain = (prev["mae"] - metrics["mae"]) / max(prev["mae"], 1e-6)
        iou_gain = metrics["edge_iou"] - prev["edge_iou"]
        improved = (mae_gain >= MIN_MAE_IMPROVE_RATIO) or (iou_gain >= MIN_IOU_IMPROVE)

    entry = {
        "round": rnd,
        "mae": metrics["mae"],
        "rmse": metrics["rmse"],
        "diff_pct": metrics["diff_pct"],
        "edge_iou": metrics["edge_iou"],
        "improved": bool(improved),
    }
    hist.append(entry)

    # Count trailing consecutive non-improved rounds (only after round 1)
    stalled = 0
    for item in reversed(hist[1:]):
        if not item["improved"]:
            stalled += 1
        else:
            break

    if stalled >= STALL_ROUNDS:
        decision = "STOP_NO_IMPROVEMENT"
    elif rnd >= MAX_ROUNDS:
        decision = "STOP_MAX_ROUNDS"
    else:
        decision = "CONTINUE"

    payload = {"max_rounds": MAX_ROUNDS, "stall_rounds": STALL_ROUNDS, "stalled_count": stalled, "decision": decision, "history": hist}
    if state_path:
        os.makedirs(os.path.dirname(os.path.abspath(state_path)), exist_ok=True)
        with open(state_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
    return payload


def run_self_test(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    w, h = 480, 270
    ref = np.full((h, w, 3), (38, 44, 52), dtype=np.uint8)
    cv2.rectangle(ref, (180, 60), (300, 210), (140, 155, 175), -1)
    cv2.circle(ref, (240, 48), 26, (185, 195, 210), -1)

    cur = ref.copy()
    # Introduce a localized geometric defect on shoulder/right side
    cv2.rectangle(cur, (275, 85), (342, 165), (90, 130, 180), -1)
    cv2.circle(cur, (240, 52), 20, (170, 180, 195), -1)

    diag_path = os.path.join(out_dir, "selftest_diag_diff.png")
    metrics = build_diagnostic_board(ref, cur, diag_path, iter_num=1)

    # Save 4 mock aligned views and assemble 2x2 sheet
    v_paths = []
    for idx, angle in enumerate(["front", "45", "side", "back"]):
        vp = os.path.join(out_dir, f"selftest_v_{angle}.png")
        img = cur.copy()
        shift = (idx - 1) * 14
        M = np.float32([[1, 0, shift], [0, 1, 0]])
        img = cv2.warpAffine(img, M, (w, h), borderValue=(38, 44, 52))
        cv2.imwrite(vp, img)
        v_paths.append(vp)
    quad_path = build_4view_sheet(v_paths, os.path.join(out_dir, "selftest_diag_4views.png"), tile_size=(320, 180))

    # Exercise stop-gate: Round 1 (baseline), Round 2 (no improve), Round 3 (max/stall)
    st_path = os.path.join(out_dir, "selftest_qa_state.json")
    if os.path.exists(st_path):
        os.remove(st_path)
    s1 = update_qa_state(st_path, metrics, iter_num=1)
    s2 = update_qa_state(st_path, metrics, iter_num=2)
    s3 = update_qa_state(st_path, metrics, iter_num=3)
    assert s1["decision"] == "CONTINUE", s1
    assert s2["decision"] == "CONTINUE", s2
    assert s3["decision"] in ("STOP_MAX_ROUNDS", "STOP_NO_IMPROVEMENT"), s3
    assert os.path.getsize(diag_path) > 5000
    assert os.path.getsize(quad_path) > 5000
    print(json.dumps({"self_test": "PASS", "cv2": cv2.__version__, "diag": diag_path, "quad": quad_path, "metrics": metrics, "stop_gate": s3["decision"]}, indent=2))


def main():
    p = argparse.ArgumentParser(description="Gray 3D Visual QA diagnostic generator (OpenCV)")
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("diagnose", help="Build combined OpenCV diagnostic image(s) for one modeling round")
    d.add_argument("--ref", required=True, help="Reference or previous render PNG")
    d.add_argument("--cur", required=True, help="Current render PNG")
    d.add_argument("--out", required=True, help="Output combined diagnostic PNG path")
    d.add_argument("--views", nargs=4, metavar=("FRONT", "DEG45", "SIDE", "BACK"), help="Optional 4 aligned renders")
    d.add_argument("--out-views", help="Output 2x2 4-view sheet PNG path (defaults next to --out)")
    d.add_argument("--size", default="640x360", help="Tile WxH (default 640x360 -> 1280x754 board)")
    d.add_argument("--threshold", type=int, default=18, help="Pixel diff threshold (0..255)")
    d.add_argument("--iter", type=int, help="Optional round number (1..3)")
    d.add_argument("--state", help="Optional qa_state.json path for 3-round / 2-stall stop gate")

    t = sub.add_parser("self-test", help="Run synthetic OpenCV + stop-gate verification")
    t.add_argument("--out-dir", required=True, help="Directory for temporary test outputs")

    args = p.parse_args()
    if args.cmd == "self-test":
        run_self_test(args.out_dir)
        return

    w_str, h_str = args.size.lower().split("x")
    tile = (int(w_str), int(h_str))
    ref_bgr = _load_bgr(args.ref, tile)
    cur_bgr = _load_bgr(args.cur, tile)
    metrics = build_diagnostic_board(ref_bgr, cur_bgr, args.out, diff_thr=args.threshold, iter_num=args.iter)

    result = {"metrics": metrics}
    if args.views:
        out_v = args.out_views or os.path.join(os.path.dirname(os.path.abspath(args.out)), "diag_4views.png")
        result["views_sheet"] = build_4view_sheet(args.views, out_v, tile_size=(480, 270))
    if args.state:
        result["gate"] = update_qa_state(args.state, metrics, iter_num=args.iter)

    print(json.dumps(result, indent=2))
    if "gate" in result and result["gate"]["decision"] != "CONTINUE":
        sys.stderr.write(f"[STOP-GATE] {result['gate']['decision']} — Stop auto-editing and show Before/After to Bos.\n")


if __name__ == "__main__":
    main()
