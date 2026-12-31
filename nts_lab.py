"""Census số học abstract Neural Transition Stitching (arXiv:2612.47550).

Chỉ dùng số liệu in trong abstract chính thức (nộp 30/12/2026):
47 dataset OGBench state-based, NTS success trung bình 73,0%, vượt mọi
mean đã công bố được đem so trên 24 dataset; 4 dataset ba/bốn khối lập
phương trung bình 69,9%, không baseline đã công bố nào vượt 17% trên
bất kỳ dataset nào trong bốn; 50 task scalar-reward: planning for
return 80,5%, suy ra một goal từ reward 82,0%, Flow Actor-Critic
60,3%. Abstract tự nhận thua graph planner ở nhiều maze, nhất là maze
có teleporter ngẫu nhiên, nhưng không in con số nào cho phần đó.

Không chạy hệ gốc. Mọi tỉ lệ dùng Fraction chính xác.
"""
from fractions import Fraction
import math

# --- Số liệu gốc từ abstract (phần trăm, một chữ số thập phân) ---
DATASETS = 47
NTS_MEAN = Fraction(730, 10)          # 73,0%
DATASETS_WON = 24                     # vượt mọi mean đã công bố
CUBE_DATASETS = 4
CUBE_MEAN = Fraction(699, 10)         # 69,9%
CUBE_BASELINE_CAP = Fraction(17)      # không baseline nào vượt 17%
SCALAR_TASKS = 50
PLAN_RETURN = Fraction(805, 10)       # 80,5%
INFER_GOAL = Fraction(820, 10)        # 82,0%
FLOW_AC = Fraction(603, 10)           # 60,3%


def win_share():
    """Tỉ lệ dataset NTS vượt mọi mean đã công bố: 24/47."""
    return Fraction(DATASETS_WON, DATASETS)


def datasets_not_won():
    return DATASETS - DATASETS_WON


def non_cube_mean():
    """Trung bình suy ra của 43 dataset còn lại từ hai trung bình đã in.

    (47*73,0 - 4*69,9) / 43 = 73,288...% — nhóm khối lập phương, dù là
    headline tương đối, nằm dưới trung bình chung về tuyệt đối.
    """
    total = DATASETS * NTS_MEAN - CUBE_DATASETS * CUBE_MEAN
    return total / (DATASETS - CUBE_DATASETS)


def cube_gap_floor():
    """Khoảng cách tối thiểu NTS - baseline trên nhóm khối: 52,9 điểm."""
    return CUBE_MEAN - CUBE_BASELINE_CAP


def cube_ratio_floor():
    """Tỉ số tối thiểu NTS/baseline trên nhóm khối: 69,9/17."""
    return CUBE_MEAN / CUBE_BASELINE_CAP


def failure_cut(new, old):
    """Phần trăm thất bại bị cắt khi success đi từ old lên new (điểm %)."""
    return ((100 - old) - (100 - new)) / (100 - old) * 100


def cube_failure_cut_floor():
    """Baseline <=17% nên thất bại baseline >=83%; NTS thất bại 30,1%."""
    return failure_cut(CUBE_MEAN, CUBE_BASELINE_CAP)


def min_cube_datasets_above_cap():
    """Ít nhất bao nhiêu trong 4 dataset khối chắc chắn vượt mốc 17%?

    Nếu chỉ 2 dataset vượt 17% thì tổng tối đa là 2*100 + 2*17 = 234
    điểm, dưới tổng đã in 4*69,9 = 279,6. Vậy ít nhất 3/4 dataset
    khối vượt trần của mọi baseline đã công bố.
    """
    total = CUBE_DATASETS * CUBE_MEAN
    for above in range(CUBE_DATASETS + 1):
        ceiling = above * 100 + (CUBE_DATASETS - above) * CUBE_BASELINE_CAP
        if ceiling >= total:
            return above
    return CUBE_DATASETS


def max_zero_units(mean, count):
    """Số dataset/task điểm 0 tối đa vẫn tương thích với trung bình đã in.

    Trung bình không chặn được phía dưới: 73,0% trên 47 dataset vẫn
    khớp nếu 12 dataset đạt 0% và 35 dataset còn lại đủ cao
    (34*100 = 3400 < 3431 = 47*73,0 <= 3500 = 35*100).
    """
    total = mean * count
    nonzero_needed = math.ceil(total / 100)
    return count - nonzero_needed


def smallest_denominator(pct):
    """Mẫu số nguyên nhỏ nhất k/n làm tròn một chữ số thập phân về pct."""
    lo = pct - Fraction(1, 20)
    hi = pct + Fraction(1, 20)
    n = 1
    while True:
        for k in range(n + 1):
            if lo <= Fraction(k * 100, n) < hi:
                return k, n
        n += 1


def wilson(k, n, z=1.96):
    """Khoảng Wilson 95% (phần trăm) cho k/n — minh họa độ bất định."""
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (centre - half) * 100, (centre + half) * 100


def constructed_baseline_mean():
    """Kịch bản cực đoan vẫn khớp mọi số đã in mà baseline thắng trung bình.

    4 dataset khối: NTS 69,9 / baseline 17. 20 dataset thắng khác:
    NTS 74 / baseline 73. 23 dataset còn lại: baseline 100, NTS lấy
    phần còn lại để trung bình chung đúng 73,0. Baseline khi đó đạt
    trung bình 81,45% — cao hơn NTS — dù thua trên đúng 24/47 dataset.
    Abstract không in mean tổng thể của bất kỳ baseline nào trên 47
    dataset, nên số đã in không loại trừ được kịch bản dạng này
    (đây là biên logic, không phải khẳng định về số thật).
    """
    nts_loss = (DATASETS * NTS_MEAN - CUBE_DATASETS * CUBE_MEAN
                - 20 * 74) / datasets_not_won()
    baseline = (CUBE_DATASETS * CUBE_BASELINE_CAP + 20 * 73
                + datasets_not_won() * 100) / DATASETS
    return nts_loss, baseline


def rounding_total_range(mean, count):
    """Khoảng tổng điểm tương thích với trung bình làm tròn một thập phân."""
    return (mean - Fraction(1, 20)) * count, (mean + Fraction(1, 20)) * count
