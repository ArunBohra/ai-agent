from functions.get_file_content import get_file_content


def test():
    content1 = get_file_content("calculator", "main.py")
    content2 = get_file_content("calculator", "pkg/calculator.py")
    content3 = get_file_content("calculator", "/bin/cat")
    content4 = get_file_content("calculator", "pkg/does_not_exist.py")

    print(content1)
    print(content2)
    print(content3)
    print(content4)


if __name__ == "__main__":
    test()
