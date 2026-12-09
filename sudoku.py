import sys


def output_subject(value, row):  # 題目排版函數
    for j in range(len(value)):
        print(value[j], end=" ")
        if (j + 1) % row == 0:
            print("\n")


def advance_game(play_game):  # 進階關卡函數
    subject1 = [
        5, 3, 4, 6, 7, "A", 9, 1, 2,
        6, "B", 2, 1, 9, 5, 3, 4, 8,
        "C", 9, 8, 3, 4, 2, 5, 6, 7,
        8, 5, 9, "E", 6, 1, 4, 2, 3,
        4, 2, 6, 8, 5, 3, 7, 9, 1,
        7, 1, 3, 9, 2, 4, 8, 5, 6,
        "H", 6, 1, 5, 3, 7, 2, 8, 4,
        "I", 8, 7, 4, 1, 9, 6, 3, 5,
        3, 4, 5, 2, 8, 6, 1, 7, 9,
    ]
    ans_all1 = [
        5, 3, 4, 6, 7, 8, 9, 1, 2,
        6, 7, 2, 1, 9, 5, 3, 4, 8,
        1, 9, 8, 3, 4, 2, 5, 6, 7,
        8, 5, 9, 7, 6, 1, 4, 2, 3,
        4, 2, 6, 8, 5, 3, 7, 9, 1,
        7, 1, 3, 9, 2, 4, 8, 5, 6,
        9, 6, 1, 5, 3, 7, 2, 8, 4,
        2, 8, 7, 4, 1, 9, 6, 3, 5,
        3, 4, 5, 2, 8, 6, 1, 7, 9,
    ]
    subject2 = [
        5, 3, 4, 6, 7, "A", 9, 1, 2,
        6, "B", 2, 1, 9, 5, 3, 4, 8,
        "C", 9, 8, 3, 4, 2, 5, 6, "D",
        8, 5, 9, "E", 6, 1, 4, 2, 3,
        4, 2, "F", 8, 5, 3, 7, 9, 1,
        7, 1, 3, 9, 2, "G", 8, 5, 6,
        "H", 6, 1, 5, 3, 7, 2, 8, 4,
        "I", 8, 7, 4, 1, 9, 6, 3, 5,
        "J", 4, 5, 2, 8, "K", 1, 7, 9,
    ]
    ans_all2 = [
        5, 3, 4, 6, 7, 8, 9, 1, 2,
        6, 7, 2, 1, 9, 5, 3, 4, 8,
        1, 9, 8, 3, 4, 2, 5, 6, 7,
        8, 5, 9, 7, 6, 1, 4, 2, 3,
        4, 2, 6, 8, 5, 3, 7, 9, 1,
        7, 1, 3, 9, 2, 4, 8, 5, 6,
        9, 6, 1, 5, 3, 7, 2, 8, 4,
        2, 8, 7, 4, 1, 9, 6, 3, 5,
        3, 4, 5, 2, 8, 6, 1, 7, 9,
    ]

    subject = 0       # 目前進行的題目
    ans_all = 0       # 目前進行圖本的解答
    answer_right = 0  # 答對題數
    user_right = 0    # 答錯題數

    for k in range(2):  # 進階關卡有兩關
        answer_right = 0
        user_right = 0
        user_wrong = 0
        bypass = 1  # 遊戲結束開關，等於 0 時結束

        if play_game == 0:
            break

        if k == 0:  # 進階第一關
            subject = subject1
            ans_all = ans_all1
            answer_right = 6  # 進階第一關有六個空格
        elif k == 1:  # 進階第二關
            subject = subject2
            ans_all = ans_all2
            answer_right = 11  # 進階第二關有十一個空格

        output_subject(subject, 9)  # 輸出題目

        while bypass == 1:
            print("要填入哪一格(英文字母) 或 輸入[Q]結束遊戲")
            which_one = input()  # 玩家選擇要作答的格位
            if which_one == "Q":  # 玩家輸入Q結束遊戲
                bypass = 0
                play_game = 0
                sys.exit("Exit Game !")
                break

            print("填入1~9的數字")  # 輸入要填入的答案
            ans_input = int(input())

            for i in range(1, 81):  # 答案判斷是否正確
                if which_one == subject[i]:
                    if ans_input == ans_all[i]:  # 答案正確
                        subject[i] = ans_all[i]  # 答案正確，格子變成答案
                        user_right += 1  # 答對題數+1
                        print("正確答案")
                        output_subject(subject, 9)  # 輸出目前進行的題目
                    else:
                        print("錯誤答案")
                        user_wrong += 1  # 答錯題數+1
                        break

            if user_right == answer_right and k == 0:  # 第一關答對完畢
                bypass = 0
                print("恭喜過關 進入下一關")
            elif user_right == answer_right and k == 1:  # 第二關答對完畢
                bypass = 0
                print("恭喜過關 遊戲結束")
                play_game = 0
            elif user_wrong >= 3:  # 答錯三題遊戲結束
                print("挑戰失敗 遊戲結束")
                break

            if user_wrong == 3:
                bypass = 0
                play_game = 0


play_game = 1
while play_game == 1:  # 遊戲一開始詢問
    print("歡迎來到數獨小遊戲！請選擇你要的難度 [1]新手關卡 or [2]進階關卡 or [Q]離開遊戲")
    difficulty = input()

    if difficulty == "Q":
        sys.exit("Exit Game !")
        break
    if difficulty == "1":
        print("新手關卡")  # 新手關卡
        subject = [4, 1, 2, 3, 3, 'A', 4, 1, 2, 3, 1, 'B', 1, 4, 'C', 2]
        ans_A = 2
        ans_B = 4
        ans_C = 3
        user_wrong = 0
        answer_right = 0
        bypass = 1
        output_subject(subject, 4)

        while bypass == 1:
            print("要填入哪一格A~C")  # 玩家選擇要作答的格位
            which_one = input()
            print("填入1~4")  # 輸入要填入的答案
            ans = int(input())

            for i in range(1, 16):
                if which_one == 'A':  # 答案判斷是否正確
                    if ans == ans_A:  # 答案正確
                        subject[5] = ans_A
                        print("正確答案")
                        output_subject(subject, 4)
                        answer_right += 1
                    else:  # 答案錯誤
                        print("錯誤答案")
                        user_wrongg += 1
                    break

                elif which_one == 'B':
                    if ans == ans_B:
                        subject[11] = ans_B
                        print("正確答案")
                        output_subject(subject, 4)
                        answer_right += 1
                    else:
                        print("錯誤答案2")
                        user_wrong += 1
                    break

                elif which_one == 'C':
                    if ans == ans_C:
                        subject[14] = ans_C
                        print("正確答案")
                        output_subject(subject, 4)
                        answer_right += 1
                    else:
                        print("錯誤答案3")
                        user_wrong += 1
                    break

            if user_wrong == 3 or answer_right == 3:
                bypass = 0

        if answer_right >= 3:
            print("恭喜通關")
        elif user_wrong >= 3:
            print("挑戰失敗")

    elif difficulty == "2":
        print("進階關卡")  # 進階關卡第一題
        advance_game(play_game)  # 進入進階關卡

sys.exit("Exit Game !")  # 遊戲結束
