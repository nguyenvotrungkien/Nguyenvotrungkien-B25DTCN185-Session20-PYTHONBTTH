import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]

def display_tickets(tickets):
    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống")
        return
    print("--- DANH SÁCH VÉ ---")
    print("Mã Vé | Tên Khách Hàng | Giá Vé | Chỗ Ngồi | Trạng Thái")
    print("-" * 60)
    for ticket in tickets:
        try:
            seat = f"{ticket['seat'][0]}-{ticket['seat'][1]}"
            status = ticket["status"]
            if status == "Cancelled":
                status += " [ĐÃ HỦY]"
            print(
                f"{ticket['ticket_id']} | "
                f"{ticket['buyer_name']} | "
                f"{ticket['price']} | "
                f"{seat} | "
                f"{status}"
            )
        except KeyError as error:
            print("Lỗi một vé đang bị thiếu dữ liệu")
            logging.error(f"Missing key while displaying ticket: {error}")
    logging.info("User viewed ticket list")
def book_ticket(tickets):
    print("--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ")
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print(f"Mã vé {ticket_id} đã tồn tại")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return
    buyer_name = input("Nhập tên khách hàng: ")
    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price > 0:
                break
            print("Giá vé phải lớn hơn 0")
        except ValueError:
            print("Giá vé phải là số")
            logging.warning("Invalid price input while booking ticket")
    seat_area = input("Nhập khu vực ghế: ").upper()
    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            if seat_number > 0:
                break
            print("Số ghế phải lớn hơn 0")
        except ValueError:
            print("Số ghế phải là số")
    tickets.append({
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_area, seat_number)
    })
    print(f"Đã đặt vé {ticket_id}")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")
def change_seat(tickets):
    print("--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ")
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            new_area = input("Nhập khu vực ghế mới: ").upper()
            while True:
                try:
                    new_seat = int(input("Nhập số ghế mới: "))
                    break
                except ValueError:
                    print("Số ghế phải là số nguyên")
            ticket["seat"] = (
                new_area,
                new_seat
            )
            print(f"Đã đổi chỗ vé {ticket_id} sang {new_area}-{new_seat}")
            logging.info(f"Seat changed for ticket {ticket_id} to {new_area}-{new_seat}")
            return
    print(f"Không tìm thấy vé {ticket_id}")
    logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
def cancel_ticket(tickets):
    print("--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ")
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            if ticket["status"] == "Cancelled":
                print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó")
                return
            ticket["status"] = "Cancelled"
            print(f"Đã hủy vé {ticket_id}")
            logging.warning(f"Ticket {ticket_id} has been cancelled")
            return
    print(f"Không tìm thấy vé {ticket_id}")
    logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
if __name__ == "__main__":
    while True:
        print("""
        === HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===
        1. Xem danh sách vé đã bán
        2. Đặt vé mới
        3. Đổi chỗ ngồi
        4. Hủy vé
        5. Thoát chương trình
        ========================================
        """)
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            display_tickets(ticket_db)
        elif choice == "2":
            book_ticket(ticket_db)
        elif choice == "3":
            change_seat(ticket_db)
        elif choice == "4":
            cancel_ticket(ticket_db)
        elif choice == "5":
            break
        elif choice == "6":
            logging.info("Ticket management system closed")
            print("Cảm ơn bạn đã sử dụng hệ thống")
        else:
            print("Lựa chọn không hợp lệ")
            logging.warning("Invalid menu choice selected")