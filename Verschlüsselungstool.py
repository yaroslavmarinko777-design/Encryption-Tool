import pyAesCrypt
import os

# Dateipfad Eingabe
path = input("Geben Sie den Dateipfad ein: ")

if not os.path.exists(path):
    print("Pfad existiert nicht")
    exit()

# Funktion der Verschlüsselung
def encryption(file, password):

    # Größe der Buffer
    buffer_size = 512 * 1024

    # Methode der Verschlüsselung
    pyAesCrypt.encryptFile(
        str(file),
        str(file) + ".crp",
        password,
        buffer_size
    )

    # Anzeige
    print("[Datei '" + str(os.path.splitext(file)[0]) + "' verschlüsselt]")

    # Quelldatai löschen
    os.remove(file)


# Funktion der Entschlüsselung
def decryption(file, password):

    # Größe der Buffer
    buffer_size = 512 * 1024

    # Methode der Entschlüsselung
    pyAesCrypt.decryptFile(
        str(file),
        str(os.path.splitext(file)[0]),
        password,
        buffer_size
    )

    # Anzeige
    print("[Datei '" + str(os.path.splitext(file)[0]) + "' entschlüsselt]")

    # Quelldatai löschen
    os.remove(file)


# Verzeichnis-Scanfunktion
def walking_by_dirs(dir, password, mode):

    # Wir durchlaufen alle Unterverzeichnisse im angegebenen Verzeichnis.
    for name in os.listdir(dir):
        path = os.path.join(dir, name)

        # Wenn wir eine Datei finden
        if os.path.isfile(path):

            try:

                # Verschlüsselung
                if mode == "1":
                    if not path.endswith(".crp"):
                        encryption(path, password)

                # Entschlüsselung
                elif mode == "2":
                    if path.endswith(".crp"):
                        decryption(path, password)

            except Exception as ex:
                print(ex)

        # Wenn ein Verzeichnis gefunden wird, wird der Vorgang wiederholt, um nach Dateien zu suchen.
        else:
            walking_by_dirs(path, password, mode)


print("1 - Verschlüsselung")
print("2 - Entschlüsselung")

mode = input("Wählen Sie eine Funktion: ")

password = input("Geben Sie das Verschlüsselungspasswort ein.: ")

walking_by_dirs(path, password, mode)
input("Drücken Sie Enter zum Beenden")



