
# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0
        self.ekan_perakkaiset_voitot = 0
        self.tokan_perakkaiset_voitot = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
            self.ekan_perakkaiset_voitot = 0
            self.tokan_perakkaiset_voitot = 0
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            self.ekan_perakkaiset_voitot = self.ekan_perakkaiset_voitot + 1
            self.tokan_perakkaiset_voitot = 0
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1
            self.tokan_perakkaiset_voitot = self.tokan_perakkaiset_voitot + 1
            self.ekan_perakkaiset_voitot = 0

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s" or eka == "s" and toka == "p" or eka == "p" and toka == "k":
            return True

        return False
