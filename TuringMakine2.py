class TuringMakinesi:
    def __init__(self):
        # Durum kümesi
        self.durumlar = {'q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'qRED'}

        # Giriş alfabesi (sadece büyük harf ve rakam kabul edilir)
        self.giris_alfabesi = set('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')

        # Bant alfabesi (giriş alfabesi + boşluk sembolü + küçük harfler)
        self.bant_alfabesi = (
            set('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')
            | {'_'}
        )

        # Başlangıç durumu
        self.baslangic_durumu = 'q0'

        # Kabul durumu
        self.kabul_durumu = 'q7'

        # Red durumu
        self.red_durumu = 'qRED'

        # Geçiş fonksiyonu
        self.gecis_fonksiyonu = self._gecis_tablosunu_olustur()

    def _gecis_tablosunu_olustur(self):
        gecisler = {}
        rakamlar = set('0123456789')
        buyuk_harfler = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        kucuk_harfler = set('abcdefghijklmnopqrstuvwxyz')
        # Geçersiz semboller: küçük harf ve boşluk
        gecersiz = kucuk_harfler | {'_'}
        tum_semboller = rakamlar | buyuk_harfler | gecersiz

        def rakam_beklenen(mevcut, sonraki):
            """Rakam beklenen durumlar için geçişleri oluştur."""
            for s in rakamlar:
                gecisler[(mevcut, s)] = (sonraki, s, 'R')
            for s in buyuk_harfler | gecersiz:
                gecisler[(mevcut, s)] = ('qRED', s, 'S')

        def harf_beklenen(mevcut, sonraki):
            """Büyük harf beklenen durumlar için geçişleri oluştur."""
            for s in buyuk_harfler:
                gecisler[(mevcut, s)] = (sonraki, s, 'R')
            for s in rakamlar | gecersiz:
                gecisler[(mevcut, s)] = ('qRED', s, 'S')

        def kabul_edilen(mevcut):
            gecisler[(mevcut, '_')] = (mevcut, '_', 'S')
            for s in tum_semboller - {'_'}:
                gecisler[(mevcut, s)] = ('qRED', s, 'S')

        # q0 → 1. karakter: Rakam
        rakam_beklenen('q0', 'q1')
        # q1 → 2. karakter: Rakam
        rakam_beklenen('q1', 'q2')
        # q2 → 3. karakter: Büyük Harf
        harf_beklenen('q2', 'q3')
        # q3 → 4. karakter: Büyük Harf
        harf_beklenen('q3', 'q4')
        # q4 → 5. karakter: Rakam
        rakam_beklenen('q4', 'q5')
        # q5 → 6. karakter: Rakam
        rakam_beklenen('q5', 'q6')
        # q6 → 7. karakter: Rakam → sonra kabul durumuna geç
        rakam_beklenen('q6', 'q7')
        # q7 → Kabul durumu: Boşluk beklenir (fazla karakter RED)
        kabul_edilen('q7')
        # qRED → Tüm sembollerde RED'de kal
        for s in tum_semboller:
            gecisler[('qRED', s)] = ('qRED', s, 'S')

        return gecisler

    def calistir(self, girdi):
        
        bant = list(girdi) + ['_']
        kafa = 0
        mevcut_durum = self.baslangic_durumu

        print("=" * 55)
        print(f"   GİRDİ  : {girdi}")
        print(f"   BANT   : {''.join(bant)}")
        print("=" * 55)
        print(f"{'  Durum':<8} {'Okunan':<10} {'Hareket':<10} Bant")
        print("-" * 55)

       
        while True:
            if kafa > len(bant):
                bant.append('_')
            okunan = bant[kafa]
            anahtar = (mevcut_durum, okunan)

           

            # Geçiş tablosunda yoksa RED
            if anahtar not in self.gecis_fonksiyonu:
                print("-" * 55)
                print(">>> Geçersiz karakter → RED")
                print("=" * 55)
                print("SONUÇ: RED")
                print("=" * 55)
                return False

            yeni_durum, yazilan, hareket = self.gecis_fonksiyonu[anahtar]


            temp_bant = list(bant)
            temp_bant[kafa] = f"[{temp_bant[kafa]}]"
            bant_str = "".join(temp_bant)
            print(f"{mevcut_durum:<8} {okunan:<10} {hareket:<10} {bant_str}")
            
           
            

            if hareket == 'R':
                kafa += 1
            elif hareket == 'L':
                kafa -= 1
            elif hareket == 'S':
                pass

            # Kabul: q7 durumunda ve bant sonu
            if mevcut_durum == self.kabul_durumu:
                if bant[kafa] != '_':
                    print("-" * 55)
                    print(">>> Kabul durumunda fazladan karakter")
                    print("=" * 55)
                    print("SONUÇ: RED")
                    print("=" * 55)
                    return False
                temp_bant = list(bant)
                if kafa < len(temp_bant):
                    temp_bant[kafa] = f"[{temp_bant[kafa]}]"
                    bant_str = "".join(temp_bant)
                print("-" * 55)
                print(f">>> Durum {self.kabul_durumu}'e ulaşıldı.")
                print("=" * 55)
                print("SONUÇ: KABUL")
                print("=" * 55)
                return True
            mevcut_durum = yeni_durum
            if mevcut_durum == self.red_durumu:
                print("-" * 55)
                print(">>> Durum qRED'e ulaşıldı")
                print("=" * 55)
                print("SONUÇ: RED")
                print("=" * 55)
                return False
            



if __name__ == "__main__":
    tm = TuringMakinesi()

    print("   Turing Makinesi - Araç Plaka Formatı Tanıyıcı      ")
    print("   Format: NNLLNNN  (N=Rakam 0-9, L=Büyük Harf A-Z)   ")
    
    girdi = input("   Lütfen bir araç plakası girin: ").strip()
    tm.calistir(girdi)