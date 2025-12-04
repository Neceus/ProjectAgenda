AGENDA = { # Contact details dictionary
    "niko": { # contact details for Niko
        "tel": "996100637",
        "email": "niko@email.com",
        "address": "Rua das Flores, 123"
    },
    "ana": { # contact details for Ana
        "tel": "98426-6810",
        "email": "ana@email.com",
        "address": "Avenida Brasil, 456"
    },
    "carlos": { # contact details for Carlos
        "tel": "98799-2202",
        "email": "carlos@email.com",
        "address": "Praça Central, 789"
    },
}

AGENDA ["ana"]["tel"] = "99999-9999" # updating Ana's telephone number  

AGENDA["lucas"] = { # adding new contact Lucas
    "tel": "91234-5678",
    "email": "lucas@email.com",
    "address": "Rua Nova, 101"
}

AGENDA.pop("carlos") # removing contact Carlos from the agenda
 
for contact in AGENDA: # iterate through each contact in the agenda
    print(contact) # prints the name of each contact

#print(AGENDA) 
#print(AGENDA["ana"]["email"]) # prints Ana's email address