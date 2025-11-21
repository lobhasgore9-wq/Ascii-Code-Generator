def Ascii_Code_Generator(Aplhabet_Special_Characters):
    total=0
    for ch in Aplhabet_Special_Characters:
        total+=ord(ch)
    return total
Data=input("Enter character:")
print("Hash Value of",Data,"is :",Ascii_Code_Generator(Data))
