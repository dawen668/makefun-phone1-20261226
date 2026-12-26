import os

LINE = "Tell my charger I loved it, tell the group chat I saw everything, and tell the alarm clock it's on its own now."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
