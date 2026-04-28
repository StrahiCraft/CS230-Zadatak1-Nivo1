# This is a sample Python script.
import socket
import hashlib


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

#1. Napisati program koji: a) sa klijentske strane prosleđuje serveru uneti
# tekst do 255 karaktera (proveriti sa klijentske strane), b) sa serverske strane
# vraća klijentu tekst enkriptovan hash funkcijom SHA-256.

def main():
    host = socket.gethostname()
    port = 8080
    client = socket.socket()
    client.connect((host, port))

    valid_message = False
    message = ""

    while(not valid_message):
        message = input("Unesite poruku: ")
        if len(message) < 256:
            valid_message = True

    client.send(message.encode())
    hashed_message = client.recv(256).decode()

    print("Heshirana poruka je: " + hashed_message)

    client.close()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
