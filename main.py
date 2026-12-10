MESSAGE = "Error ERR_SOCKS_NOT_FOUND: your left sock has left the chat, so laundry will now proceed in single-sock mode."

def main():
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(MESSAGE)

if __name__ == '__main__':
    main()
