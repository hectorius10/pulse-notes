notes = []

def add_notes (note) :
    notes.append(note)

def list_note () :
    if notes != [] :
        for n in notes :
            print(n)
    print("votre liste est vide !")

def del_note () :
    notes.pop()

    