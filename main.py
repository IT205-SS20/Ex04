import logging


logging.basicConfig(
    filename='roster_app.log',
    level=logging.DEBUG,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)


roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def calculate_actual_pay(player_dict):
    """Tính toán và trả về số lương thực nhận dựa trên trạng thái thi đấu."""
    try:
        base_salary = float(player_dict["salary"])
        status = player_dict["status"]
        
        if status == "Benched":
            return base_salary * 0.5
        return base_salary
    except KeyError:
        return 0.0


def display_roster(roster_list):
    """Hiển thị bảng danh sách tuyển thủ và bẫy lỗi KeyError dữ liệu hỏng."""
    logging.info("Coach viewed the team roster.")
    
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)

    for p in roster_list:
        try:
            status = p["status"]
        except KeyError:
            status = "Unknown"

        display_name = f"{p.get('name', 'N/A')} [DỰ BỊ]" if status == "Benched" else p.get('name', 'N/A')
        
        salary_str = f"{p.get('salary', 0):,.1f}"
        
        print(f"{p.get('player_id', 'N/A'):<8} | {display_name:<20} | {p.get('role', 'N/A'):<15} | {salary_str:<12} | {status}")


def sign_player(roster_list):
    """Chiêu mộ tuyển thủ, bắt bẫy mã ID và kiểm tra định dạng lương."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    if any(p.get("player_id") == player_id for p in roster_list):
        print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")


def update_player_status(roster_list):
    """Điều chỉnh mức lương hoặc trạng thái cho tuyển thủ đang có trong đội."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    player = next((p for p in roster_list if p.get("player_id") == player_id), None)

    if not player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {player.get('name')}")
    print(f"Vị trí: {player.get('role')}")
    print(f"Lương hiện tại: {player.get('salary'):,.1f}")
    print(f"Trạng thái hiện tại: {player.get('status')}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()

    if choice == '1':
        while True:
            try:
                new_salary_input = input("Nhập mức lương mới: ").strip()
                new_salary = float(new_salary_input)
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                
                old_salary = player['salary']
                player['salary'] = new_salary
                print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")
                
    elif choice == '2':
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        
        if status_choice == '1':
            player['status'] = "Active"
        elif status_choice == '2':
            player['status'] = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return
            
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} status to {player['status']}")
    else:
        print("Lựa chọn không hợp lệ.")


def generate_payroll_report(roster_list):
    """Tính toán quỹ lương tổ chức phải trả, bẫy lỗi thiếu Key dữ liệu."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 80)

    total_payroll = 0.0
    error_flag = False

    for p in roster_list:
        try:
            _ = p["salary"]
            _ = p["status"]
            
            actual_pay = calculate_actual_pay(p)
            total_payroll += actual_pay
            
            print(f"{p['player_id']:<8} | {p['name']:<15} | {p['status']:<10} | {p['salary']:<12,.1f} | {actual_pay:,.1f}")
            
        except KeyError as e:
            error_flag = True
            logging.error(f"Missing key while generating payroll report: {str(e)}")
            continue

    if error_flag:
        print("-" * 80)
        print("Lỗi: Một số tuyển thủ đang bị thiếu dữ liệu và không được cộng vào quỹ.")
        
    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")


def display_menu():
    """Hiển thị giao diện hệ thống cho Huấn luyện viên trưởng."""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
    print("1. Xem đội hình thi đấu hiện tại")
    print("2. Chiêu mộ tuyển thủ mới")
    print("3. Cập nhật lương & Trạng thái thi đấu")
    print("4. Báo cáo quỹ lương hàng tháng")
    print("5. Thoát hệ thống")
    print("==================================================")


def main():
    """Luồng hoạt động chính của chương trình."""
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == '1':
            display_roster(roster)
        elif choice == '2':
            sign_player(roster)
        elif choice == '3':
            update_player_status(roster)
        elif choice == '4':
            generate_payroll_report(roster)
        elif choice == '5':
            logging.info("System closed.")
            print("\nĐang đóng hệ thống... Tạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")


if __name__ == "__main__":
    main()