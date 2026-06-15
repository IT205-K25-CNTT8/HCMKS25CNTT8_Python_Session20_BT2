player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_bonus(records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in records:
        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]

            matches = int(matches)
            mmr = int(mmr)

            bonus = calculate_bonus(matches, mmr)

            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")

        except ValueError:
            name = record[0]
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")

        continue

process_bonus(player_records)