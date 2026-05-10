import pyAesCrypt
import os

path = input("Geben Sie den Dateipfad ein: ")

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


# Verzeichnis-Scanfunktion
def walking_by_dirs(dir, password):
    # Wir durchlaufen alle Unterverzeichnisse im angegebenen Verzeichnis.
    for name in os.listdir(dir):
        path = os.path.join(dir, name)

        # Wenn wir eine Datei finden, verschlüsseln wir sie.
        if os.path.isfile(path):
            try:
                encryption(path, password)
            except Exception as ex:
                print(ex)
        # Wenn wir ein Verzeichnis finden, wiederholen wir den Vorgang, um nach Dateien zu suchen.
        else:
            walking_by_dirs(path, password)


password = input("Geben Sie das Verschlüsselungspasswort ein.: ")
walking_by_dirs(path, password)




