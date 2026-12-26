import importlib.util
from pathlib import Path


def fonksiyon_yukle(dosya_yolu, fonksiyon_adi):
    kok_dizin = Path(__file__).resolve().parent
    tam_yol = kok_dizin / dosya_yolu
    spec = importlib.util.spec_from_file_location(fonksiyon_adi, tam_yol)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return getattr(modul, fonksiyon_adi)


def testleri_calistir():
    dogrusal_arama = fonksiyon_yukle("konular/01-dogrusal-arama/arama.py", "dogrusal_arama")
    ikili_arama = fonksiyon_yukle("konular/02-ikili-arama/arama.py", "ikili_arama")
    kabarcik = fonksiyon_yukle("konular/03-kabarcik-siralama/siralama.py", "kabarcik_siralamasi")
    secmeli = fonksiyon_yukle("konular/04-secmeli-siralama/siralama.py", "secmeli_siralamasi")
    araya_sokma = fonksiyon_yukle("konular/05-araya-sokma-siralamasi/siralama.py", "araya_sokma_siralamasi")

    assert dogrusal_arama([10, 25, 30, 45], 30) == 2
    assert dogrusal_arama([10, 25, 30, 45], 99) == -1

    assert ikili_arama([5, 12, 18, 24, 37], 24) == 3
    assert ikili_arama([5, 12, 18, 24, 37], 7) == -1

    karisik = [38, 27, 43, 3, 9, 82, 10]
    beklenen = sorted(karisik)

    assert kabarcik(karisik.copy()) == beklenen
    assert secmeli(karisik.copy()) == beklenen
    assert araya_sokma(karisik.copy()) == beklenen

    print("Tüm 5 algoritma testi başarıyla geçti!")


if __name__ == "__main__":
    testleri_calistir()
