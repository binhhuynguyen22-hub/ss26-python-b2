 # Lớp cha: Khuôn mẫu Tướng (Nhưng không dùng thư viện ABC)
class Hero:
    def use_ultimate(self):
        # Ném ra lỗi nếu lớp con quên ghi đè hàm này
        raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")

# Lớp con 1: Pháp Sư (Code đúng)
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Lỗi thiết kế)
class Assassin(Hero):
    # Lập trình viên quên ghi đè use_ultimate(), tự chế ra hàm mới
    def stealth_kill(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN LỖI RUNTIME ---
print("--- LOADING TRẬN ĐẤU ---")
# Việc khởi tạo Sát Thủ diễn ra trót lọt, không hề có cảnh báo nào!
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình (Polymorphism)
for hero in team_heroes:
    hero.use_ultimate()

# Phân tích lỗi
# câu 1. vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism) như 
# khi được gọi, biến hero sẽ tham chiếu tới các đối tượng như Mage hay Assassin để in ra các skill của nhân vật
# câu 2. chương trình sẽ văng lỗi NotImplementedError vào thời điểm khi câu lệnh hero.use_ultimate 
# việc báo lỗi này sẽ là thảm họa đối với trải nghiệm người chơi vì 
# Dữ liệu trận đấu có thể bị mất, trải nghiệm người dùng tệ, trận đấu bị hủy giữa chừng
# câu 3. lỗi sẽ văng ra vào thời điểm loading 
# câu 4. Nguyên lý Fail Fast (Thất bại nhanh/Báo lỗi sớm) được thể hiện để giúp lập trình viên có lợi ích. 
# có thể sửa lỗi sớm, giúp hệ thống ổn định

# sửa code
from abc import ABC, abstractmethod
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")
class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")
print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(),Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()