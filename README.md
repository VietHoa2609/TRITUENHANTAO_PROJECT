# 🎮 TrituenHantao Project - Game Caro AI

Một trò chơi Caro (Gomoku 15x15) viết bằng **Python + Pygame** với AI sử dụng **Minimax + Alpha-Beta Pruning**.

---

## 📋 Mục lục
1. [Giới thiệu](#giới-thiệu)
2. [Cấu trúc dự án](#cấu-trúc-dự-án)
3. [Cài đặt](#cài-đặt)
4. [Cách chơi](#cách-chơi)
5. [Thuật toán AI](#thuật-toán-ai)
6. [Benchmark & Thống kê](#benchmark--thống-kê)

---

## 🎯 Giới thiệu

**Caro AI** là một trò chơi trí tuệ nhân tạo có thể:
- ✅ Đánh với con người (Player vs AI)
- ✅ Tự chơi với chính nó (AI vs AI - Benchmark)
- ✅ Sử dụng Minimax + Alpha-Beta Pruning để tìm nước đi tối ưu
- ✅ Hiển thị thống kê thời gian, nodes, và điểm đánh giá

---

## 📁 Cấu trúc dự án

```
TRITUENHANTAO_PROJECT/
│
├── core/
│   ├── __init__.py          # Package init + exports
│   ├── constants.py         # Hằng số, SCORES, cấu hình
│   ├── game_logic.py        # Logic trò chơi (check win, moves...)
│   └── ai_engine.py         # Minimax + Alpha-Beta + Heuristic
│
├── ui/
│   ├── __init__.py
│   ├── board_ui.py          # Vẽ bàn cờ + quân cờ
│   ├── sidebar.py           # Hiển thị thống kê AI
│   └── menu.py              # Menu chọn chế độ
│
├── assets/
│   ├── images/              # board.png, x_stone.png, o_stone.png
│   └── sounds/              # move.wav, win.wav (optional)
│
├── logs/
│   └── history.txt          # Lư lịch sử game
│
├── main.py                  # Entry point & Game loop
├── requirements.txt         # Dependencies
└── README.md                # Hướng dẫn này
```

---

## 🚀 Cài đặt

### 1. Clone/Download Project
```bash
cd TRITUENHANTAO_PROJECT
```

### 2. Cài đặt Dependencies
```bash
pip install -r requirements.txt
```

**requirements.txt** bao gồm:
- `pygame==2.5.0` - Framework vẽ game
- `numpy==1.24.0` - Numerical computation (nếu cần)

### 3. Chạy Game
```bash
python main.py
```

---

## 🎮 Cách chơi

### Menu Chính
```
╔════════════════════════════════════╗
║   CARO AI AGENT SYSTEM             ║
║                                    ║
║  [1] PLAYER vs AI                  ║
║  [2] AI vs AI (Benchmark)          ║
║  [3] EXIT GAME                     ║
╚════════════════════════════════════╝
```

### Chế độ Player vs AI (PVA)
- **Bạn**: Chơi với quân **X** (Đen)
- **AI**: Chơi với quân **O** (Trắng)
- **Cách chơi**: Click chuột vào ô trống trên bàn cờ

### Chế độ AI vs AI (AVA)
- Hai AI tự chơi với nhau
- Dùng để benchmark hiệu suất thuật toán

### Phím tắt
| Phím | Tác dụng |
|------|---------|
| **R** | Restart (Bắt đầu lại) |
| **U** | Undo move (Hoàn tác nước đi) |
| **ESC** | Quay lại menu |

---

## 🧠 Thuật toán AI

### 1. **Minimax Algorithm**
- Mô phỏng tất cả các nước đi có thể từ độ sâu hiện tại
- Tree depth = 3 (AI suy nghĩ 3 nước)
- Trả về nước đi tối ưu sau khi đánh giá tất cả branches

### 2. **Alpha-Beta Pruning**
- Cắt tỉa những nhánh không cần thiết
- **Alpha**: Giá trị tối đa đã tìm thấy (cho Maximizer)
- **Beta**: Giá trị tối thiểu đã tìm thấy (cho Minimizer)
- **Pruning**: Nếu `beta <= alpha`, cắt bỏ nhánh

### 3. **Move Ordering**
- Sắp xếp các nước đi theo điểm ước lượng
- Các nước hay nhất được duyệt trước
- **Lợi ích**: Alpha-Beta cắt tỉa hiệu quả hơn → Tìm kiếm nhanh hơn

### 4. **Iterative Deepening**
- Tìm kiếm từ depth 1, 2, 3, ...
- Dừng khi hết thời gian hoặc tìm thấy nước đi thắng
- **Lợi ích**: Phân bổ thời gian công bằng, dễ dàng đặt time limit

### 5. **Heuristic Evaluation (Gomoku)**
Hàm đánh giá bàn cờ dựa trên pattern Gomoku:

```
Pattern             Điểm        Ý nghĩa
─────────────────────────────────────────
5 liên tiếp     100,000      Thắng tuyệt đối
4 hở 2 đầu      10,000       Cực kỳ nguy hiểm
4 chặn 1 đầu     1,500       Rất nguy hiểm
3 hở 2 đầu       1,000       Tạo bẫy 3-3
3 chặn 1 đầu       150       Bình thường
2 hở 2 đầu         100       Yếu
2 chặn 1 đầu        10       Rất yếu
```

**Công thức đánh giá**:
```
Score = (Tấn công của AI) - 1.2 × (Phòng ngự chống đối thủ)
```

### 6. **Radius Search Optimization**
- Chỉ xét các ô trong bán kính 2 ô quanh quân cờ đã đặt
- Giảm không gian tìm kiếm: 225 ô → ~30 ô
- **Tốc độ**: Tăng ~7-10 lần

---

## 📊 Benchmark & Thống kê

Sidebar hiển thị:
- **Algorithm**: Tên thuật toán (Alpha-Beta Pruning)
- **Nodes Visited**: Số node đã duyệt
- **Static Eval**: Điểm đánh giá nước đi
- **Exec Time**: Thời gian suy nghĩ (ms)
- **Current Turn**: Lượt hiện tại (X hay O)

### Ví dụ Output
```
==================================================
AI (O) đang suy nghĩ...
==================================================
Nước đánh: (7, 8)
Điểm đánh giá: 15420
Node duyệt: 2847
Thời gian: 523.45ms
```

---

## 🔧 Cấu hình AI

Để thay đổi độ khó, sửa **main.py**:

```python
# Độ sâu tìm kiếm (depth = 3 = nước đi trước, 3 nước tiếp)
move, score, exec_time, nodes = active_ai.get_best_move_iterative(
    self.game,
    max_depth=4,      # ← Tăng để AI khó hơn
    time_limit=3.0    # ← Tăng thời gian suy nghĩ
)
```

| Depth | Khó độ | Thời gian |
|-------|--------|-----------|
| 2 | Dễ | <100ms |
| 3 | Trung bình | 500-800ms |
| 4 | Khó | 2-4s |
| 5 | Rất khó | 10s+ |

---

## 🐛 Debugging

### In Debug Info
Thêm dòng này vào **main.py** (update_ai method):
```python
print(f"Nước đánh: ({r}, {c})")
print(f"Điểm: {score}")
print(f"Nodes: {nodes}")
```

### Xem Chi Tiết Move Ordering
```python
# Trong AIPlayer.move_ordering()
print(f"Top 5 moves: {move_scores[:5]}")
```

---

## 📝 Ghi chú

- **Không load được image**: Code sẽ tự vẽ bằng màu/hình dạng cơ bản (X = dấu, O = tròn)
- **AI không move**: Kiểm tra console output, có thể lỗi import hoặc logic
- **Game lag**: Giảm `max_depth` hoặc tăng `SEARCH_RADIUS` để quét nhanh hơn

---

## 👨‍💻 Tác giả

**Trương Trí Tuấn Hàn Tảo** - 2026

---

## 📄 License

MIT License - Tự do sử dụng và sửa đổi
