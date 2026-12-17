from tuomari import Tuomari


class KiviPaperiSakset:
    @staticmethod
    def luo_peli(tyyppi):
        from kps_parempi_tekoaly import KPSParempiTekoaly
        from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
        from kps_tekoaly import KPSTekoaly

        if tyyppi.endswith("a"):
            return KPSPelaajaVsPelaaja()

        elif tyyppi.endswith("b"):
            return KPSTekoaly()

        elif tyyppi.endswith("c"):
            return KPSParempiTekoaly()
        else:
            return None

    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(
            tokan_siirto
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if self.peli_paattynyt(tuomari):
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if self.peli_paattynyt(tuomari):
            print(f"{self.voittajan_nimi(tuomari)} voitti!")

        print("Kiitos!")
        print(tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto, tuomari):
        if self.peli_paattynyt(tuomari):
            return None

        if tokan_siirto is None:
            tokan_siirto = self._toisen_siirto(ekan_siirto, tulosta=False)

        if self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(
            tokan_siirto
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)

        return tokan_siirto

    def peli_paattynyt(self, tuomari):
        return tuomari.ekan_pisteet >= 5 or tuomari.tokan_pisteet >= 5

    def voittajan_nimi(self, tuomari):
        if tuomari.ekan_pisteet >= 5:
            return "Pelaaja 1"
        if tuomari.tokan_pisteet >= 5:
            return "Pelaaja 2"
        return None

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto, tulosta=True):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
