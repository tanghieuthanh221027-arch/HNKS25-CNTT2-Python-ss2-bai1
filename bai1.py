# code đã sửa 
print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate >= 60 and heart_rate <= 100:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
else:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")

print("Triage process completed.")

# luồng thực thi từ trên xuống dưới của if-elif-else : 
# if là điểm kiểm tra đầu tiên , nếu đúng thì sẽ chạy tiếp
# elif kiểm tra khi if hoặc elif trên nó bị False
# else tự động chạy nếu như các câu lệnh trên trả về False 

# dựa vào luồng thực thi của if-elif-else : lỗi RED bị bỏ qua vì : 
# lúc đầu đã chạy lệnh heart_rate > 100 mà ở dưới lại heart_rate > 120 thì điều kiện luôn đúng nên chỉ chạy câu lệnh if đầu tiên và bỏ qua elif phía dưới 