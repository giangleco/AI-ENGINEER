"""
Docstring for Chap1.tokenization
- LLM ko hiểu trực tiếp chữ cái hay các kí tự mà tự tính toán trên các con số  sau đó dự đoán ra chữ cái hay kí tự tiếp theo. 
=> Vì vậy cần phải chuyển đổi các chữ cái hay kí tự thành các con số  nguyên để LLM có thể hiểu được.  (Token IDs)
I. Lý thuyết cơ bản về Tokenization:

1. Cắt theo từ (Word-level): Mỗi từ là một token ( ví dụ: "Hello world" => ["Hello", "world"])
- Nhược điểm: Không thể xử lý các từ chưa xuất hiện trong tập dữ liệu huấn luyện (Out-of-vocabulary words), số liệu nhiều

2. Cắt theo ký tự/Byte -level: Mỗi ký tự là một token (ví dụ: "Hello world" => ["H", "e", "l", "l", "o", " ", "w", "o", "r", "l", "d"])
- Nhược điểm: Số lượng token nhiều, khó học được ngữ nghĩa của từ
- Ưu điểm: Có thể xử lý được các từ chưa xuất hiện trong tập dữ liệu huấn luyện (Out-of-vocabulary words)

3. Cắt theo từ phụ ( Giải pháp dung hòa tối ưu giữa Word-level và Byte-level): Mỗi từ phụ là một token (ví dụ: "Hello world" => ["Hello", "world"])
- Giữ 256 byte UTF-8 làm nền tảng, sau đó liên tục gộp các cặp byte xuất hiện nhiều nhất để tạo ra các token mới.
- Ưu điểm: Giữ được ngữ nghĩa của từ, có thể xử lý được các từ chưa xuất hiện trong tập dữ liệu huấn luyện (Out-of-vocabulary words),
- Nhược điểm: Cần phải huấn luyện mô hình để tìm ra các token phụ
- Đây là phương pháp được sử dụng phổ biến trong các mô hình ngôn ngữ lớn
4. Tóm tắt ưu nhược điểm của các phương pháp Tokenization:
┌──► Word-level (Cắt theo từ)
                       │    ├── Từ vựng phình to (hàng triệu từ)
                       │    └── Gãy ngay khi gặp từ lạ / sai chính tả (OOV - Out Of Vocabulary)
                       │
[Văn bản thô (Text)] ──┼──► Byte-level (Cắt theo từng Byte UTF-8 thuần)
                       │    ├── 256 byte cơ bản (0 - 255) ──► Không bao giờ thiếu từ (No OOV)
                       │    └── Chuỗi bị dài ra gấp 3-4 lần ──► Attention O(N²) ngốn VRAM GPU!
                       │
                       └──► Subword BPE (Byte Pair Encoding - Chuẩn LLM)
                            ├── Giữ 256 byte gốc + Liên tục gộp cặp xuất hiện nhiều nhất
                            └── Nén câu "This is some text" từ 17 bytes ──► còn đúng 4 Token IDs!

II. Nâng cao hơn về Tokenization:
2.1 Thuật toán Byte-Pair Encoding (BPE)

"""


