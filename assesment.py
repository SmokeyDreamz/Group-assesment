def casino(quarters, m1, m2, m3):
    plays = 0
    while quarters > 0:
        m1 += 1
        plays += 1
        quarters -= 1
        if m1 == 35:
            quarters += 30
        m2 += 1
        plays += 1
        quarters -= 1
        if m2 == 100:
            quarters += 60
        m3 += 1
        plays += 1
        quarters -= 1
        if m3 == 10:
            quarters += 9
    else:
        print(f"Martha plays {plays} before going broke.")
casino(48, 3, 10, 4)
    