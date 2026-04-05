# 🛠️ DEVELOPMENT GUIDE - Caro AI Project

Tài liệu này giải thích cụ thể các tối ưu hóa, thuật toán, và cách AI hoạt động.

---

## 🔍 Tổng quan kiến trúc

```
main.py (Game Loop)
    ├── handle_events() ───────→ Xử lý input người chơi
    ├── update_ai() ────────────→ AI suy nghĩ + tìm nước đi
    └── render() ───────────────→ Vẽ game
         │
         ├── board_ui.draw_grid/pieces() ───→ Vẽ bàn cờ
         ├── sidebar_ui.draw(stats) ────────→ Vẽ thống kê AI
         └── board_ui.highlight_last_move() → Highlight nước đi
```

---

## 🎯 AI Flow Chi Tiết

### 1. **get_best_move_iterative() - Entry Point**

```python
def get_best_move_iterative(game, max_depth=3, time_limit=2.0):
    """
    Iterative Deepening:
    - Depth 1: Tìm nước đi nông nhất (nhanh)
    - Depth 2: Tìm nước đi sâu hơn
    - Depth 3: Tìm nước đi sâu nhất
    - Dừng nếu hết thời gian hoặc tìm thấy WIN
    """
    for depth in range(1, max_depth + 1):
        eval_score, move = minimax(game, depth, -∞, +∞, True)
        if eval_score >= WIN_5:
            break  # Thắng tuyệt đối, không cần tìm sâu hơn
        if time.time() > time_limit:
            break  # Hết thời gian
    return (move, score, time_ms, nodes)
```

### 2. **minimax() - Core Algorithm**

```python
def minimax(game, depth, alpha, beta, maximizing):
    """
    Maximizing (AI suy nghĩ): max(eval của các nước)
    Minimizing (Đối thủ): min(eval của các nước AI)
    
    Alpha-Beta Pruning:
    - Nếu eval > beta: Cắt tỉa nhánh Minimizer (beta <= alpha)
    - Nếu eval < alpha: Cắt tỉa nhánh Maximizer (beta <= alpha)
    """
    if depth == 0:
        return evaluate_board(game.board), None
    
    moves = move_ordering(game.get_potential_moves())
    
    if maximizing:
        max_eval = -∞
        for move in moves:
            game.make_move(move, AI)
            eval, _ = minimax(game, depth-1, alpha, beta, False)
            game.undo_move()
            
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha: break  # Prune
        return max_eval, best_move
    else:
        # Tương tự với min
```

### 3. **evaluate_board() - Heuristic Gomoku**

**Cách hoạt động**:
1. Duyệt tất cả ô trống trên bàn cờ
2. Với mỗi ô, tính điểm nếu AI đánh vào đó
3. Cộng tất cả điểm tấn công
4. Tính điểm phòng ngự (chặn đối thủ) và trừ đi

**Pattern Evaluation**:
```
Nước đánh: (r, c) = 5 quân liên tiếp
Score[tấn công] = +100,000 (WIN_5)

Nước đánh: (r, c) = 4 quân hở 2 đầu
Score[tấn công] = +10,000 (ALIVE_4)

Nước đánh: (r, c) = 3 quân hở 2 đầu
Score[tấn công] = +1,000 (ALIVE_3)

...

TOTAL_SCORE = ∑(Tấn công) - 1.2 × ∑(Phòng ngự)
```

### 4. **count_line() - Pattern Detection**

```python
def count_line(r, c, dr, dc, player):
    """
    Đếm quân liên tiếp theo hướng (dr, dc)
    
    Ví dụ: (r=7, c=8) có quân X
           Hướng ngang: XXX.X
           count=4, left_blocked=False, right_blocked=True
           (bị chặn ở bên phải)
    """
    # Đếm theo hướng (+dr, +dc)
    nr, nc = r + dr, c + dc
    count = 1
    while 0 <= nr < 15 and board[nr][nc] == player:
        count += 1
        nr += dr
        nc += dc
    left_blocked = (board[nr][nc] != EMPTY) if in_bounds else True
    
    # Đếm theo hướng (-dr, -dc)
    # ... tương tự ...
    
    return count, left_blocked, right_blocked
```

---

## ⚡ Các tối ưu hóa

### 1. **Radius Search** ⭐⭐⭐
**Vấn đề**: Bàn cờ 15×15 = 225 ô, quá nhiều để duyệt
**Giải pháp**: Chỉ xét ô trong bán kính 2 ô quanh quân cờ có sẵn
**Lợi ích**: Giảm nước từ 225 → ~30 ô, tăng tốc ~7 lần

```python
def get_potential_moves(priority=True):
    potential = set()
    for r, c in board:
        if board[r][c] != EMPTY:
            # Quét vùng 2 ô quanh (r, c)
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    if is_empty(r+dr, c+dc):
                        potential.add((r+dr, c+dc))
    return sorted(potential)  # Sắp xếp ưu tiên giữa bàn cờ
```

### 2. **Move Ordering** ⭐⭐
**Vấn đề**: Alpha-Beta chỉ hiệu quả nếu nước tốt được duyệt trước
**Giải pháp**: Tính điểm heuristic cho từng nước trước, sắp xếp giảm dần
**Lợi ích**: Cắt tỉa nhiều nhánh hơn → Tìm kiếm nhanh hơn

```python
def move_ordering(moves, board):
    move_scores = []
    for r, c in moves:
        # Tính điểm nhanh (rough evaluation)
        my_score = evaluate_position(r, c, AI)
        opp_score = evaluate_position(r, c, opponent)
        total = my_score - 0.9*opp_score
        move_scores.append(((r,c), total))
    
    move_scores.sort(key=lambda x: x[1], reverse=True)
    return [x[0] for x in move_scores]  # Top moves first
```

### 3. **Iterative Deepening** ⭐⭐
**Vấn đề**: Depth cố định có thể dư thừa thời gian hoặc quá ít
**Giải pháp**: Tìm từ depth 1, 2, 3... dừng khi hết thời gian
**Lợi ích**: Phân bổ thời gian công bằng, dễ set time limit

```python
for depth in range(1, 5):
    best_move, score = minimax(depth)
    if score >= WIN:
        break  # Dừng nếu tìm thấy WIN
    if elapsed_time > time_limit:
        break  # Dừng nếu hết thời gian
```

### 4. **Alpha-Beta Pruning** ⭐⭐⭐
**Vấn đề**: Minimax duyệt tất cả node (exponential)
**Giải pháp**: Cắt bỏ nhánh không cần thiết khi alpha >= beta
**Lợi ích**: Giảm node duyệt từ b^d → b^(d/2) (b=branching factor)

```python
if maximizing_player:
    for move in moves:
        eval = minimax(move, depth-1, alpha, beta, False)
        if eval > best:
            best = eval
            alpha = max(alpha, eval)
        if beta <= alpha:  # ← PRUNE!
            break
```

---

## 🧮 Ví dụ Minimax chi tiết

```
Depth 1 (AI suy nghĩ 1 nước):
                      [AI Turn - Max]
                    /        |        \
            Move1(80)  Move2(120)  Move3(60)
            
Max picks: Move2 = 120

Depth 2 (AI suy nghĩ 2 nước: AI → Đối thủ):
                  [AI Turn]
                /          \
        Move1(80)         Move2(120)
        /       \         /
    Opp1(75)  Opp2(85) Opp3(100)
    
    Min picks: Opp1(75)    Min picks: Opp3(100)
    Move1 eval = 75        Move2 eval = 100
    
Max picks: Move2(100) > Move1(75) = final: 100
```

---

## 📊 Benchmark Results (Ví dụ)

```
Mode: AI vs AI (Depth 3, Time limit 2s)
──────────────────────────────────────

Move 1 (AI O):
  - Nodes: 2,847
  - Time: 523.45 ms
  - Eval: 15,420
  - Position: (7, 7)  ← Center opening

Move 2 (AI X):
  - Nodes: 4,156
  - Time: 892.13 ms
  - Eval: -8,720 (defensive)
  - Position: (8, 7)  ← Block center

Move 3 (AI O):
  - Nodes: 3,692
  - Time: 401.67 ms
  - Eval: 22,150 (offensive)
  - Position: (6, 7)

...AI O wins after 15 moves
```

---

## 🔧 Tối ưu hóa thêm (Advanced)

### Alpha-Beta với Transposition Table
```python
# Lưu kết quả đã tính để tránh tính lại
tt = {}  # hash -> (depth, eval)

def minimax(game, depth, ...):
    key = hash(game.board, depth)
    if key in tt:
        return tt[key]  # Reuse
    
    # ... tính toán ...
    tt[key] = result
    return result
```

### Quiescence Search
```python
# Sau khi đạt depth limit, tiếp tục tìm nếu có nước "tấn công"
# (5 quân, 4 quân, 3 quân) để tránh "horizon effect"
```

### Opening Book / Endgame Database
```python
# Lưu những opening/endgame chuẩn Gomoku
# Tra cứu nhanh hơn minimax
```

---

## 🐛 Debug & Profiling

### Đẩy Version Tối ưu hơn
1. **Depth = 4**: +2 giây tính toán, ~100k nodes
2. **Depth = 5**: +10 giây, ~500k nodes, đạt tới 10k+ node/depth

### Kiểm tra CPU/Memory
```python
import cProfile
cProfile.run('ai.get_best_move_iterative(...)')
# Xem hàm nào lâu nhất
```

---

## 📚 Tài liệu thêm

- **Minimax**: https://en.wikipedia.org/wiki/Minimax
- **Alpha-Beta**: https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning
- **Gomoku Rules**: https://en.wikipedia.org/wiki/Gomoku

---

Viết bởi: Trương Trí Tuấn Hàn Tảo (2026)
