"""In 6 bảng census từ số liệu abstract arXiv:2612.47550."""
from nts_lab import (
    CUBE_DATASETS, CUBE_MEAN, DATASETS, FLOW_AC, INFER_GOAL, NTS_MEAN,
    PLAN_RETURN, SCALAR_TASKS, constructed_baseline_mean, cube_failure_cut_floor,
    cube_gap_floor, cube_ratio_floor, datasets_not_won, failure_cut,
    max_zero_units, min_cube_datasets_above_cap, non_cube_mean,
    rounding_total_range, smallest_denominator, wilson, win_share,
)


def pct(fr):
    return f"{float(fr):.2f}%"


print("== Bảng 1: thắng theo dataset ==")
print(f"vượt mọi mean đã công bố: 24/{DATASETS} = {pct(win_share() * 100)}")
print(f"không vượt: {datasets_not_won()}/{DATASETS}")
lo, hi = wilson(24, DATASETS)
print(f"Wilson 95% cho 24/47: [{lo:.2f}%; {hi:.2f}%]")
print("24 là đúng ngưỡng đa số tối thiểu của 47 (23,5)")

print("\n== Bảng 2: nhóm khối lập phương vs phần còn lại ==")
print(f"4 dataset khối: {pct(CUBE_MEAN)}; 43 dataset còn lại suy ra: "
      f"{pct(non_cube_mean())}")
print(f"khoảng cách tối thiểu so với trần baseline 17%: "
      f"{float(cube_gap_floor()):.1f} điểm, tỉ số >= "
      f"{float(cube_ratio_floor()):.3f}x")
print(f"cắt thất bại tương đối tối thiểu: "
      f"{float(cube_failure_cut_floor()):.2f}%")
print(f"dataset khối chắc chắn vượt trần 17%: ít nhất "
      f"{min_cube_datasets_above_cap()}/{CUBE_DATASETS}")

print("\n== Bảng 3: 50 task scalar-reward ==")
for name, val in [("planning for return", PLAN_RETURN),
                  ("suy ra một goal", INFER_GOAL)]:
    print(f"{name}: {pct(val)} vs Flow Actor-Critic {pct(FLOW_AC)} "
          f"(+{float(val - FLOW_AC):.1f} điểm, "
          f"{float(val / FLOW_AC):.3f}x, cắt "
          f"{float(failure_cut(val, FLOW_AC)):.2f}% thất bại)")
print(f"hai biến thể NTS chênh nhau {float(INFER_GOAL - PLAN_RETURN):.1f} "
      f"điểm; suy ra goal cắt thêm "
      f"{float(failure_cut(INFER_GOAL, PLAN_RETURN)):.2f}% thất bại")

print("\n== Bảng 4: trung bình không chặn phía dưới ==")
for name, mean, count in [("47 dataset", NTS_MEAN, DATASETS),
                          ("4 dataset khối", CUBE_MEAN, CUBE_DATASETS),
                          ("plan return 50 task", PLAN_RETURN, SCALAR_TASKS),
                          ("infer goal 50 task", INFER_GOAL, SCALAR_TASKS),
                          ("Flow AC 50 task", FLOW_AC, SCALAR_TASKS)]:
    print(f"{name}: trung bình {pct(mean)} vẫn khớp với tối đa "
          f"{max_zero_units(mean, count)} đơn vị điểm 0")

print("\n== Bảng 5: mẫu số nguyên nhỏ nhất tương thích ==")
for val in [NTS_MEAN, CUBE_MEAN, PLAN_RETURN, INFER_GOAL, FLOW_AC]:
    k, n = smallest_denominator(val)
    print(f"{pct(val)} -> {k}/{n} = {k / n * 100:.4f}%")

print("\n== Bảng 6: biên logic + làm tròn ==")
nts_loss, baseline = constructed_baseline_mean()
print(f"kịch bản khớp mọi số đã in: NTS ở 23 dataset thua đạt "
      f"{pct(nts_loss)}, baseline trung bình chung {pct(baseline)} "
      f"> {pct(NTS_MEAN)}")
lo, hi = rounding_total_range(NTS_MEAN, DATASETS)
print(f"tổng điểm 47 dataset tương thích làm tròn: "
      f"[{float(lo):.2f}; {float(hi):.2f})")
lo, hi = rounding_total_range(CUBE_MEAN, CUBE_DATASETS)
print(f"tổng điểm 4 dataset khối: [{float(lo):.2f}; {float(hi):.2f})")
for n in (50, 100, 500, 1000):
    lo, hi = wilson(round(0.73 * n), n)
    print(f"Wilson minh họa 73% với n={n} episode: [{lo:.2f}%; {hi:.2f}%]")
