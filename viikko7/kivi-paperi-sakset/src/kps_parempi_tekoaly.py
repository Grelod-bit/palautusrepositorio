from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._parannettu_tekoaly = TekoalyParannettu(10)

    def _toisen_siirto(self, ensimmaisen_siirto, tulosta=True):
        tekoalyn_siirto = self._parannettu_tekoaly.anna_siirto()
        if tulosta:
            print(f"Tietokone valitsi: {tekoalyn_siirto}")
        self._parannettu_tekoaly.aseta_siirto(ensimmaisen_siirto)
        return tekoalyn_siirto
