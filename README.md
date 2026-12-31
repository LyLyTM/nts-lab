# nts-lab — Census số học abstract Neural Transition Stitching (arXiv:2612.47550)

Đọc kỹ abstract của *Neural Transition Stitching: Offline RL without
Deep Value Functions* (Pranaya Jajoo và Harshit Sikchi — nộp
30/12/2026, https://arxiv.org/abs/2612.47550) và kiểm tra xem các con
số trong abstract tự nó suy ra được điều gì, và điều gì không suy ra
được. Không chạy hệ gốc; mọi tỉ lệ dùng `Fraction` chính xác, thư
viện chuẩn thuần.

## Hệ thống trong paper (theo abstract)

NTS học các "slot" — nhóm tọa độ quan sát cần chỉ định cùng nhau
trong subgoal — từ trọng số của một policy goal-conditioned, đóng
băng policy, rời rạc hóa slot và nối transition từ các trajectory
khác nhau thành đồ thị hữu hạn, rồi giải phương trình Bellman trên
đồ thị để chọn subgoal. Không mạng nào được huấn luyện trên Bellman
target. Trên 47 dataset OGBench dạng state-based, NTS đạt success
trung bình 73,0% và vượt mọi mean đã công bố được đem so trên 24
dataset. Trên bốn dataset có ba hoặc bốn khối lập phương, NTS đạt
trung bình 69,9% trong khi không baseline đã công bố nào vượt 17%
trên bất kỳ dataset nào trong bốn dataset đó. NTS thua các graph
planner gần đây ở nhiều maze, nhất là maze có teleporter ngẫu nhiên.
Trên 50 task chỉ định bằng scalar reward, dùng lại cùng slot và
policy: planning for return thành công 80,5% episode, suy ra một goal
duy nhất từ reward thành công 82,0%, so với 60,3% của Flow
Actor-Critic — mean đã công bố tốt nhất được đem so.

Abstract không in: số episode mỗi dataset/task đứng sau mọi tỉ lệ;
tên và mean tổng thể của các baseline trên 47 dataset; success theo
từng dataset khối; bất kỳ con số nào cho maze/teleporter; số slot,
kích thước đồ thị, chi phí planning; số seed và CI cho mọi trung
bình.

## Phát hiện census

1. **24/47 là đúng ngưỡng đa số tối thiểu.** 24/47 = 51,06% dataset
   NTS vượt mọi mean đã công bố; 23 dataset còn lại không vượt, và
   abstract không nói thua bao nhiêu. Wilson 95% cho 24/47 là
   [37,24%; 64,72%] — đếm thắng theo dataset, tự nó, không tách được
   khỏi một lần chia gần như đều. Điểm mạnh thật nằm ở chữ "mọi":
   thắng là thắng toàn bộ baseline được đem so, nhưng số baseline và
   biên thắng đều không in.
2. **Nhóm khối là headline tương đối, không phải tuyệt đối.** Từ hai
   trung bình đã in suy ra 43 dataset còn lại đạt 73,29% — cao hơn
   69,9% của nhóm khối. Giá trị của nhóm khối nằm ở phía baseline:
   trần 17% cho khoảng cách tối thiểu 52,9 điểm, tỉ số tối thiểu
   4,11x, cắt ít nhất 63,73% thất bại tương đối. Và ít nhất 3/4
   dataset khối chắc chắn tự vượt trần 17% đó (nếu chỉ 2 dataset
   vượt, tổng tối đa 2×100 + 2×17 = 234 < 279,6 điểm đã in).
3. **Scalar-reward: khoảng cách lớn, biến thể đơn giản hơn thắng.**
   Planning for return hơn Flow Actor-Critic 20,2 điểm (1,335x, cắt
   50,88% thất bại); suy ra một goal duy nhất hơn 21,7 điểm (1,360x,
   cắt 54,66%). Đáng chú ý: biến thể suy ra một goal thắng biến thể
   planning for return 1,5 điểm, cắt thêm 7,69% thất bại — abstract
   không bàn vì sao cách đơn giản hơn lại tốt hơn, và không có CI để
   biết 1,5 điểm có vượt nhiễu hay không.
4. **Trung bình không chặn được phía dưới.** 73,0% trên 47 dataset
   vẫn tương thích với 12 dataset đạt 0% (34×100 = 3.400 < 3.431
   điểm tổng đã in). Tương tự 80,5% và 82,0% trên 50 task vẫn khớp
   với 9 task điểm 0; 60,3% của Flow Actor-Critic khớp với 19 task
   điểm 0. Phân phối theo dataset/task là thứ abstract giấu kín nhất.
5. **Mean tổng thể của baseline không bị neo.** Abstract không in
   mean 47 dataset của bất kỳ baseline nào. Một kịch bản cực đoan
   vẫn khớp mọi số đã in — khối 69,9 vs 17, hai mươi dataset thắng
   khác 74 vs 73, 23 dataset còn lại NTS 72,67 vs baseline 100 — cho
   baseline trung bình chung 81,45%, cao hơn 73,0% của NTS, dù thua
   trên đúng 24/47 dataset. Đây là biên logic chứ không phải khẳng
   định về số thật, nhưng nó cho thấy tuyên bố "vượt mọi mean trên
   24 dataset" không tự nó nói NTS thắng ở trung bình chung.
6. **Mẫu số và bất định đều vắng mặt.** Mẫu số nguyên nhỏ nhất tương
   thích với các tỉ lệ đã in: 73,0% → 27/37, 69,9% → 51/73, 80,5% →
   33/41, 82,0% → 41/50, 60,3% → 35/58 — không tỉ lệ nào tự neo được
   số episode. Wilson minh họa cho 73%: n=50 episode cho [58,33%;
   82,53%], n=1.000 cho [70,16%; 75,66%]. Điểm yếu tự khai —
   maze/teleporter — không một con số: "many mazes" không mẫu số,
   nên phần thua của NTS không định lượng được từ abstract.

## Chạy

```bash
python3 benchmark.py          # 6 bảng census
python3 -m unittest -v        # 14 test
```

## English summary

An arithmetic census of the Neural Transition Stitching abstract
(arXiv:2612.47550): the 24/47 dataset win count is the bare majority
threshold (Wilson 95% [37.2%, 64.7%]); the cube datasets' 69.9% sits
below the implied 73.29% of the other 43, with its value in the
baseline ceiling of 17% (≥52.9-point gap, ≥4.11x, at least 3 of 4 cube
datasets individually above that ceiling); on scalar-reward tasks
inferring a single goal (82.0%) beats planning for return (80.5%),
both well above Flow Actor-Critic (60.3%); the printed means remain
compatible with up to 12 zero-scoring datasets, and with a constructed
scenario where a baseline's overall mean (81.45%) exceeds NTS's 73.0%
despite losing on exactly 24/47 datasets. Exact `Fraction` arithmetic,
standard library only.
