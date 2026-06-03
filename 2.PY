raw_sender_name = input("- Nhập tên người gửi: ")
raw_receiver_name = input("- Nhập tên người nhận: ")
raw_sender_phone = input("- Nhập số điện thoại người gửi: ")
raw_receiver_phone = input("- Nhập số điện thoại người nhận: ")

sender_name = raw_sender_name.strip().title()
receiver_name = raw_receiver_name.strip().title()

sender_phone = raw_sender_phone.strip()
receiver_phone = raw_receiver_phone.strip()

masked_sender_phone = sender_phone[:3] + "*****" + sender_phone[-2:]
masked_receiver_phone = receiver_phone[:3] + "*****" + receiver_phone[-2:]

thong_tin_tuple = (sender_name, receiver_name, masked_sender_phone, masked_receiver_phone)

print("\n" + "=" * 40)
print("KẾT QUẢ TỪ TUPLE:")
print("=" * 40)
print(thong_tin_tuple[0])
print(thong_tin_tuple[1])
print(thong_tin_tuple[2])
print(thong_tin_tuple[3])

thong_tin_dict = {
    "sender_name": thong_tin_tuple[0],
    "receiver_name": thong_tin_tuple[1],
    "sender_phone": thong_tin_tuple[2],
    "receiver_phone": thong_tin_tuple[3]
}

print("\n" + "=" * 40)
print("KẾT QUẢ TỪ DICTIONARY:")
print("=" * 40)
print(thong_tin_dict["sender_name"])
print(thong_tin_dict["receiver_name"])
print(thong_tin_dict["sender_phone"])
print(thong_tin_dict["receiver_phone"])
print("=" * 40)