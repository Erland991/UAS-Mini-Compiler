def salam():
    print('Sugeng rawuh saka Yogyakarta')
def utama():
    print('Mlebet jeneng:')
    jeneng = input()
    if (len(jeneng) > 0):
        salam()
    else:
        print('Ora ono jeneng')
utama()