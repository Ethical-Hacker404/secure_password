import random
import string

def generate_password(length=12):
    """Genera una password casuale e sicura."""
    
    # Caratteri che comporranno la password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Garantire che la password contenga almeno un elemento di ciascun tipo
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    
    # Riempi il resto della password
    password += random.choices(characters, k=length - 4)
    
    # Mescola i caratteri per renderla veramente casuale
    random.shuffle(password)
    
    return "".join(password)

# Esecuzione dello script
if __name__ == "__main__":
    
    # Chiedi all'utente la lunghezza
    try:
        lunghezza = int(input("Inserisci la lunghezza desiderata (min. 8): ") or 12)
        if lunghezza < 8:
            lunghezza = 8
    except ValueError:
        print("Input non valido, usando la lunghezza predefinita (12).")
        lunghezza = 12

    password_generata = generate_password(lunghezza)
    
    print("\n--- Password Sicura Generata ---")
    print(f"La tua nuova password è: {password_generata}")
    print("------------------------------\n")
