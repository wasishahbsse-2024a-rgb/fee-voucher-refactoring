SCHOLARSHIP_LIMIT = 50000
SCHOLARSHIP_PERCENT = 10


def calculate_total_fee(number_of_courses, fee_per_course):
    return number_of_courses * fee_per_course


def calculate_scholarship(total_fee):
    if total_fee > SCHOLARSHIP_LIMIT:
        return total_fee * SCHOLARSHIP_PERCENT / 100
    return 0


def display_fee_voucher(student_name, number_of_courses, fee_per_course):
    total_fee = calculate_total_fee(number_of_courses, fee_per_course)
    scholarship = calculate_scholarship(total_fee)
    final_fee = total_fee - scholarship
    print(student_name, number_of_courses, fee_per_course,
          total_fee, scholarship, final_fee)


display_fee_voucher("Ali", 4, 15000)
display_fee_voucher("Sara", 3, 18000)
display_fee_voucher("Omar", 2, 12000)
