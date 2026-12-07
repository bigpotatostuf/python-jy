text = input("File name: ").strip().lower()
ext = text[text.rfind('.')+1 : ]
match ext:
    case "gif" | "jpeg" | "png":
        print(f"image/{ext}")
    case "pdf" | "zip":
        print(f"application/{ext}")
    case "jpg":
        print("image/jpeg")
    case "txt":
        print("text/plain")
    case _:
        print("application/octet-stream")
        