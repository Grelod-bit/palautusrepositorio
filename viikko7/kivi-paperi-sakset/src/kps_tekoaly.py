from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._tekoaly = Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto, tulosta=True):
        tekoalyn_siirto = self._tekoaly.anna_siirto()
        if tulosta:
            print(f"Tietokone valitsi: {tekoalyn_siirto}")
        return tekoalyn_siirto
