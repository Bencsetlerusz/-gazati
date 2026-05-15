class jarmu:
    rendszam = ''
    hengerurtartalom = 0
    uzemanyag = ''
    indulas = 0
    erkezes = 0

    def __init__(self, sor):
        adat = sor.strip().split(';')
        self.rendszam = adat[0]
        self.hengerurtartalom = int(adat[1])
        self.uzemanyag = adat[2]
        self.indulas = int(adat[3])
        self.erkezes = int(adat[4])

    def koltseg(self):
        ktg = 0
        if self.uzemanyag == "benzin":
            ktg = 317
            if self.hengerurtartalom<=1000:
                ktg *= 8
            elif self.hengerurtartalom<=1500:
                ktg *= 9
            elif self.hengerurtartalom<=2000:
                ktg *= 10
            elif self.hengerurtartalom<=3000:
                ktg *= 12
            else:
                ktg *= 14
        else:
            ktg = 317
            if self.hengerurtartalom<=1500:
                ktg *= 6
            elif self.hengerurtartalom<=2000:
                ktg *= 7
            elif self.hengerurtartalom<=3000:
                ktg *= 8
            else:
                ktg *= 10                
        return ktg*(self.megtettUt()//100)
