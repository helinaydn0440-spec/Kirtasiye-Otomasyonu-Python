import os

while(True):
    print("========== Ana Menü =========")
    print("(P) - Personel")
    print("(U) - Ürün")
    print("(S) - Satış")
    print("(Ç) - Çıkış")
    secim=input("seçmek istediğiniz işlemin baş harfini girinin:").upper()
    if(secim=="P"):
        if(os.path.exists("Personel.ha")==False):
            dosya=open("Personel.ha","r",encoding="utf-8")
            dosya.close()
            print("Personel dosyası bulunamadı... Yeni dosya oluşturuldu...")
        Personel=[]
        with open("Personel.ha","r",encoding="utf-8") as dosya:
            for satir in dosya:
                Personel.append(satir.strip())
        while(True):
            print("********** Personel İşlemleri **********")
            print("1) Ekleme")
            print("2) Silme")
            print("3) Güncelleme")
            print("4) Tümünü silme")
            print("5) Araya Ekle")
            print("6) Bul")
            print("7) Sırala")
            print("8) Listeleme")
            print("9) Ana Menüye Dön")
            print("0) Çıkış")
            altSecim=input("Seçmek istediğiniz işlemin rakamaını giriniz: ")
            if(altSecim=="1"):
                print("*** Ekleme İşlemleri ***")
                while True:
                    ad= input("Ad: ")
                    if(len(ad)<2 or (ad.replace(' ','').isalpha()==False)):
                        print("\tAd sadece metinsel ifadelerden oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    soyad= input("Soyad: ")
                    if(len(soyad)<2 or (soyad.replace(' ','').isalpha()==False)):
                        print("\tSoyad sadece metinsel ifadelerden oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    telefon= input("Telefon: ")
                    if(len(telefon)!=11 or telefon.isdigit()==False):
                        print("\tTelefon numarası 11 rakamdan oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    tcNo= input("TcNo: ")
                    if(len(tcNo)!=11 or tcNo.isdigit()==False):
                        print("\tTcNo 11 rakamdan oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    gorev= input("Görev: ")
                    if(len(gorev)<=0 or (gorev.replace(' ','').isalpha()==False)):
                        print("\tGörev sadece metinsel ifadelerden oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                Personel.append(ad+"-"+soyad+"-"+telefon+"-"+tcNo+"-"+gorev)
                with open("Personel.ha","a",encoding="utf-8") as dosya:
                    dosya.write(ad+"-"+soyad+"-"+telefon+"-"+tcNo+"-"+gorev+"\n")
                    print("Ekleme işlemleri tamamlandı...")
            elif(altSecim=="2"):
                print("Silme işlemleri \n\n Dosyada kayıtlı personel ---------")
                print("Ad-Soyad-Telefon-TcNo-Görev-")
                satirNo=1
                for satir in Personel:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                silinecekSatirNo=int(input("Silinecek satır Numarası: "))
                del Personel[silinecekSatirNo-1]
                with open("Personel.ha","w",encoding="utf-8") as dosya:
                    for personel in Personel:
                        dosya.write(personel+"\n")
                print("kayıt silindi")
            elif(altSecim=="3"):
                print("güncelleme işlemleri \n\n Dosyada kayıtlı personel ---------")
                print("Ad-Soyad-Telefon-TcNo-Görev-")
                satirNo=1
                for satir in Personel:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                guncellenecekSatirNo=int(input("güncellenecek satır Numarası: "))
                Bilgi= Personel[guncellenecekSatirNo-1]
                parcaliBilgiler= str(Bilgi).split('-')
                ad= input(f"Ad:{parcaliBilgiler[0]}\nYeni Ad:")
                soyad= input(f"Soyad:{parcaliBilgiler[1]}\nYeni Soyad:")
                telefon= input(f"Telefon:{parcaliBilgiler[2]}\nYeni Telefon:")
                tcNo= input(f"TcNo:{parcaliBilgiler[3]}\nYeni TcNo:")
                gorev= input(f"Görev:{parcaliBilgiler[4]}\nYeni Görev:")
                Personel[guncellenecekSatirNo-1]= ad+"-"+soyad+"-"+telefon+"-"+tcNo+"-"+gorev
                with open("Personel.ha","w",encoding="utf-8") as dosya:
                    for personel in Personel:
                        dosya.write(personel+"\n")
                print("Güncelleme işlemleri tamamlandı.")
            elif(altSecim=="4"):
                print("Tüm kayıtları silme işlemleri !!!")
                onay=input("Dosyadaki tüm kayıtlar Silinecektir. Devam Etmek İstiyor Musunuz?(E-H) ").upper()
                if(onay=="E"):
                    Personel.clear
                    dosya=open("Personel.ha","w",encoding="utf-8")
                    dosya.close()
                    print("Dosyadaki Tüm kayıtlar Silindi...")
                else:
                    print("Silme İşlemi İptal Edildi..")
            elif(altSecim=="5"):
                print("Araya Ekleme işlemleri \n Dosyada kayıtlı personel ---------")
                print("Ad-Soyad-Telefon-TcNo-Görev-")
                satirNo=1
                for satir in Personel:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                arayaEklenecekSatirNo=int(input("Araya Eklenecek satır Numarası: "))
                ad=input("Ad: ")
                soyad=input("Soyad: ")
                telefon=input("Telefon: ")
                tcNo=input("TcNo: ")
                gorev=input("Görev:")
                bilgi=ad+"-"+soyad+"-"+telefon+"-"+tcNo+"-"+gorev
                Personel.insert(arayaEklenecekSatirNo-1,bilgi)
                with open("Personel.ha","w",encoding="utf-8") as dosya:
                    for personel in Personel:
                        dosya.write(personel+"\n")
                print(f"kayıt{arayaEklenecekSatirNo} Nolu Sıraya Eklendi...")
            elif(altSecim=="6"):   
                print("Arama İşlemleri(Bul)-------")
                print("1 - Ad' a göre ara")
                print("2 - Soyad' a göre ara")
                print("3 - Telefon' a göre ara")
                print("4 - TcNo' a göre ara ")
                print("5 - Görev' e göre ara")
                print("6 - Tümüne de ara ")
                araSecim=int (input("Arama seçiminiz:"))
                arananbilgi=input("Aranacak değeri giriniz:")
                if(araSecim>0 and araSecim<6):
                    satirNo=0
                    for personel in Personel:
                        parcalar=str(personel).split('-')
                        if(arananbilgi in parcalar[araSecim-1]):
                            satirNo+=1
                            print(f"{satirNo}) {personel}")
                    if(satirNo==0):
                        print("Aranan bilgi bulunamadı...")
                    else:
                        print(f"{satirNo} Adet kayıt bulundu...")
                elif(araSecim==6):
                    satirNo=0
                    for personel in Personel:
                        if(arananbilgi in personel):
                            satirNo+=1
                            print(f"{satirNo}) {personel}")
                    if(satirNo==0):
                        print("Aranan bilgi bulunamadı...")
                    else:
                        print(f"{satirNo} Adet kayıt bulundu...")
                else:
                    print("Yanlış Seçim...")
                input("Arama işlemi tamamlandı...Menü için entera basınız...")
            elif(altSecim=="7"):
                print("kayıtları Sıralama---------")
                print("1 - kalıcı Sırala ve Listele")
                print("2 - Geçici Sıralama ve Listele")
                siralamaSecim=input("Seçiminiz ").upper()
                if(siralamaSecim=="1"):
                    Personel.sort()
                    satirNo=1
                    with open("Personel.ha","w",encoding="utf-8") as dosya:
                        for personel in Personel:
                            dosya.write(personel+"\n")
                            print(f"{satirNo}) {personel.strip()}")
                            satirNo+=1
                    print("Kayıtlar Sirali olarak dosyaya yazıldı...")
                elif(siralamaSecim=="2"):
                    Personel_kopya=Personel[:]
                    Personel_kopya.sort()
                    satirNo=1
                    for personel in Personel_kopya:                            
                        print(f"{satirNo}) {personel.strip()}")
                        satirNo+=1
                    print("Kayıtlar Geçici olarak sıralandı ve ekrana yazdırıldı...")
                input("Menü için entera basınız...")
            elif(altSecim=="8"):
                print(" ----------Listeleme İşlemleri---------")
                print(" Dosyada kayıtlı personel ---------")
                print("Ad-Soyad-Telefon-TcNo-Görev-")
                satirNo=1
                for satir in Personel:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                input("Menü'ye Dönmek için enter basınız.")
            elif(altSecim=="9"):
                 break               
            elif(altSecim=="0"):
                exit()
            else:
                print("Yanlış seçim yaptınız tekrar deneyiniz...")
    elif(secim=="U" or secim=="Ü"):
        if(os.path.exists("Urun.ha")==False):
            dosya=open("Urun.ha","r",encoding="utf-8")
            dosya.close()
            print("Ürün  dosyası bulunamadı... Yeni dosya oluşturuldu...")
        Urun=[]
        with open("Urun.ha","r",encoding="utf-8") as dosya:
            for satir in dosya:
                Urun.append(satir.strip())
        while(True):
            print("********** Ürün İşlemleri **********")
            print("1) Ekleme")
            print("2) Silme")
            print("3) Güncelleme")
            print("4) Tümünü silme")
            print("5) Araya Ekle")
            print("6) Bul")
            print("7) Sırala")
            print("8) Listeleme")
            print("9) Ana Menüye Dön")
            print("0) Çıkış")
            altSecim=input("Seçmek istediğiniz işlemin rakamaını griniz: ")
            if(altSecim=="1"):
                print("*** Ekleme İşlemleri ***")
                while True:
                    urunkod=input("Ürün Kodu: ")
                    if(len(urunkod)!=13 or urunkod.isdigit()==False):
                        print("\tÜrün kodu 13 rakamdan oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    ad= input("Ad: ")
                    if(len(ad)<2 or (ad.replace(' ','').isalpha()==False)):
                        print("\tAd sadece metinsel ifadelerden oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    fiyat= input("Fiyat: ")
                    if(int(fiyat)<=0 or fiyat.isdigit()==False):
                        print("\tFiyat en fazla 1 rakamdan oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    stokAdet=input("stokAdet: ")
                    if(int(stokAdet)<=0 or stokAdet.isdigit()==False):
                        print("\tStokadet 1 rakamdan oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                Urun.append(urunkod+"-"+ad+"-"+fiyat+"-"+stokAdet)
                with open("Urun.ha","a",encoding="utf-8") as dosya:
                    dosya.write(urunkod+"-"+ad+"-"+fiyat+"-"+stokAdet+"\n")
                    print("Ekleme işlemleri tamamlandı...")
            elif(altSecim=="2"):
                print("Silme işlemleri \n\n Dosyada kayıtlı Ürün---------")
                print("urunKod-Ad-Fiyat-StokAdet-")
                satirNo=1
                for satir in Urun:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                silinecekSatirNo=int(input("Silinecek satır Numarası: "))
                del Urun[silinecekSatirNo-1]
                with open("Urun.ha","w",encoding="utf-8") as dosya:
                    for urun in Urun:
                        dosya.write(urun+"\n")
                print("kayıt silindi")
            elif(altSecim=="3"):
                print("güncelleme işlemleri \n\n Dosyada kayıtlı Urun ---------")
                print("UrunKod-Ad-Fiyat-StokAdet-")
                satirNo=1
                for satir in Urun:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                guncellenecekSatirNo=int(input("güncellenecek satır Numarası: "))
                Bilgi= Urun[guncellenecekSatirNo-1]
                parcaliBilgiler= str(Bilgi).split('-')
                urunKod= input(f"UrunKod:{parcaliBilgiler[0]}\nYeni UrunKod:")
                ad= input(f"Ad:{parcaliBilgiler[1]}\nYeni Ad:")
                fiyat= input(f"Fiyat:{parcaliBilgiler[2]}\nYeni Fiyat:")
                stokAdet= input(f"StokAdet:{parcaliBilgiler[3]}\nYeni StokAdet:")
                Urun[guncellenecekSatirNo-1]= urunKod+"-"+ad+"-"+fiyat+"-"+stokAdet
                with open("Urun.ha","w",encoding="utf-8") as dosya:
                    for urun in Urun:
                        dosya.write(urun+"\n")
                print("Güncelleme işlemleri tamamlandı.")
            elif(altSecim=="4"):
                print("Tüm kayıtları silme işlemleri !!!")
                onay=input("Dosyadaki tüm kayıtlar Silinecektir. Devam Etmek İstiyor Musunuz?(E-H)").upper()
                if(onay=="E"):
                    Urun.clear
                    dosya=open("Urun.ha","w",encoding="utf-8")
                    dosya.close()
                    print("Dosyadaki Tüm kayıtlar Silindi...")
                else:
                    print("Silme İşlemi İptal Edildi..")
            elif(altSecim=="5"):
                print("Araya Ekleme işlemleri \n Dosyada kayıtlı Urun ---------")
                print("urunKod-Ad-Fiyat-StokAdet-")
                satirNo=1
                for satir in Urun:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                arayaEklenecekSatirNo=int(input("Araya Eklenecek satır Numarası: "))
                urunKod=input("UrunKod: ")
                ad=input("Ad: ")
                fiyat=input("Fiyat: ")
                stokAdet=input("StokAdet: ")
                bilgi=urunKod+"-"+ad+"-"+fiyat+"-"+stokAdet
                Urun.insert(arayaEklenecekSatirNo-1,bilgi)
                with open("Urun.ha","w",encoding="utf-8") as dosya:
                    for urun in Urun:
                        dosya.write(urun+"\n")
                print(f"kayıt{arayaEklenecekSatirNo} Nolu Sıraya Eklendi...")
            elif(altSecim=="6"):   
                print("Arama İşlemleri(Bul)-------")
                print("1 - urunKod' a göre ara")
                print("2 - ad' a göre ara")
                print("3 - fiyat' a göre ara")
                print("4 - stokAdet' a göre ara ")
                print("5 - Tümüne de ara ")
                araSecim=int (input("Arama seçiminiz:"))
                arananbilgi=input("Aranacak değeri giriniz:")
                if(araSecim>0 and araSecim<5):
                    satirNo=0
                    for urun in Urun:
                        parcalar=str(urun).split('-')
                        if(arananbilgi in parcalar[araSecim-1]):
                            satirNo+=1
                            print(f"{satirNo}) {urun}")
                    if(satirNo==0):
                        print("Aranan bilgi bulunamadı...")
                    else:
                        print(f"{satirNo} Adet kayıt bulundu...")
                elif(araSecim==5):
                    satirNo=0
                    for urun in Urun:
                        if(arananbilgi in urun):
                            satirNo+=1
                            print(f"{satirNo}) {urun}")
                    if(satirNo==0):
                        print("Aranan bilgi bulunamadı...")
                    else:
                        print(f"{satirNo} Adet kayıt bulundu...")
                else:
                    print("Yanlış Seçim...")
                input("Arama işlemi tamamlandı...Menü için entera basınız...")
            elif(altSecim=="7"):
                print("kayıtları Sıralama---------")
                print("1 - kalıcı Sırala ve Listele")
                print("2 - Geçici Sıralama ve Listele")
                siralamaSecim=input("Seçiminiz ").upper()
                if(siralamaSecim=="1"):
                    Urun.sort()
                    satirNo=1
                    with open("Urun.ha","w",encoding="utf-8") as dosya:
                        for urun in Urun:
                            dosya.write(urun+"\n")
                            print(f"{satirNo}) {urun.strip()}")
                            satirNo+=1
                    print("Kayıtlar Sirali olarak dosyaya yazıldı...")
                elif(siralamaSecim=="2"):
                    Urun_kopya=Urun[:]
                    Urun_kopya.sort()
                    satirNo=1
                    for urun in Urun_kopya:                            
                        print(f"{satirNo}) {urun.strip()}")
                        satirNo+=1
                    print("Kayıtlar Geçici olarak sıralandı ve ekrana yazdırıldı...")
                input("Menü için entera basınız...")
            elif(altSecim=="8"):
                print("-------- Listeleme İşlemleri--------")
                print(" Dosyada kayıtlı Urun---------")
                print("urunKod-Ad-Fiyat-StokAdet-")
                satirNo=1
                for satir in Urun:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                input("Menü ye dönmek için enter basınız.")
            elif(altSecim=="9"):
                 break               
            elif(altSecim=="0"):
                exit()
            else:
                print("Yanlış seçim yaptınız tekrar deneyiniz...")
    elif(secim=="S"):
        if(os.path.exists("Satis.ha")==False):
            dosya=open("Satis.ha","r",encoding="utf-8")
            dosya.close()
            print("Satis dosyası bulunamadı... Yeni dosya oluşturuldu...")
        Satis=[]
        with open("Satis.ha","r",encoding="utf-8") as dosya:
            for satir in dosya:
                Satis.append(satir.strip())
        while(True):
            print("********** Satış İşlemleri **********")
            print("1) Ekleme")
            print("2) Silme")
            print("3) Güncelleme")
            print("4) Tümünü silme")
            print("5) Araya Ekle")
            print("6) Bul")
            print("7) Sırala")
            print("8) Listeleme")
            print("9) Ana Menüye Dön")
            print("0) Çıkış")
            altSecim=input("Seçmek istediğiniz işlemin rakamaını giriniz: ")
            if(altSecim=="1"):
                print("*** Ekleme İşlemleri ***")
                while True:
                    tarih= input("Tarih(gg.aa.yyyy): ")
                    temiz=tarih.replace(".","").replace("/","")
                    if len(temiz)!= 8 or temiz.isdigit()==False :
                        print("\tTarih gg.aa.yyyy şeklinde olmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    musteri= input("Müşteri: ")
                    if(len(musteri)<2 or (musteri.replace(' ','').isalpha()==False)):
                        print("\tMüsteri sadece metinsel ifadelerden oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    urun= input("Ürün: ")
                    if(len(urun)<2 or (urun.replace(' ','').isalpha()==False)):
                        print("\tÜrün sadece metinsel ifadelerden oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    adet= input("Adet: ")
                    if(int(adet)<=0 or adet.isdigit()==False):
                        print("\tAdet satışı en az 1 tane olmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                while True:
                    tutar=input("Tutar: ")
                    if(int(tutar)<=0 or tutar.isdigit()==False):
                        print("\tTutar en az 1 rakamdan oluşmalıdır.")
                        print("\tTekrar",end="")
                    else:
                        break
                Satis.append(tarih+"-"+musteri+"-"+urun+"-"+adet+"-"+tutar)
                with open("Satis.ha","a",encoding="utf-8") as dosya:
                    dosya.write(tarih+"-"+musteri+"-"+urun+"-"+adet+"-"+tutar+"\n")
                    print("Ekleme işlemleri tamamlandı...")
            elif(altSecim=="2"):
                print("Silme işlemleri \n\n Dosyada kayıtlı Satis ---------")
                print("tarih-musteri-urun-adet-tutar-")
                satirNo=1
                for satir in Satis:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                silinecekSatirNo=int(input("Silinecek satır Numarası: "))
                del Satis[silinecekSatirNo-1]
                with open("Satis.ha","w",encoding="utf-8") as dosya:
                    for satis in Satis:
                        dosya.write(satis+"\n")
                print("kayıt silindi")
            elif(altSecim=="3"):
                print("güncelleme işlemleri \n\n Dosyada kayıtlı Satis ---------")
                print("tarih-musteri-urun-adet-tutar-")
                satirNo=1
                for satir in Satis:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                guncellenecekSatirNo=int(input("güncellenecek satır Numarası: "))
                Bilgi= Satis[guncellenecekSatirNo-1]
                parcaliBilgiler= str(Bilgi).split('-')
                tarih= input(f"Tarih:{parcaliBilgiler[0]}\nYeni Tarih:")
                musteri= input(f"Musteri:{parcaliBilgiler[1]}\nYeni Müsteri:")
                urun= input(f"Urun:{parcaliBilgiler[2]}\nYeni Urun:")
                adet=input(f"Adet:{parcaliBilgiler[3]}\nYeni Adet:")
                tutar= input(f"Tutar:{parcaliBilgiler[4]}\nYeni Tutar:")
                Satis[guncellenecekSatirNo-1]= tarih+"-"+musteri+"-"+urun+"-"+adet+"-"+tutar
                with open("Satis.ha","w",encoding="utf-8") as dosya:
                    for satis in Satis:
                        dosya.write(Satis+"\n")
                print("Güncelleme işlemleri tamamlandı.")
            elif(altSecim=="4"):
                print("Tüm kayıtları silme işlemleri !!!")
                onay=input("Dosyadaki tüm kayıtlar Silinecektir. Devam Etmek İstiyor Musunuz?(E-H)").upper()
                if(onay=="E"):
                    Satis.clear
                    dosya=open("Satis.ha","w",encoding="utf-8")
                    dosya.close()
                    print("Dosyadaki Tüm kayıtlar Silindi...")
                else:
                    print("Silme İşlemi İptal Edildi..")
            elif(altSecim=="5"):
                print("Araya Ekleme işlemleri \n Dosyada kayıtlı Satis ---------")
                print("tarih-musteri-urun-adet-tutar-")
                satirNo=1
                for satir in Satis:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                arayaEklenecekSatirNo=int(input("Araya Eklenecek satır Numarası: "))
                tarih=input("Tarih: ")
                musteri=input("Müsteri: ")
                urun=input("Urun: ")
                adet=input("Adet: ")
                tutar=input("Tutar: ")
                bilgi=tarih+"-"+musteri+"-"+urun+"-"+adet+"-"+tutar
                Satis.insert(arayaEklenecekSatirNo-1,bilgi)
                with open("Satis.ha","w",encoding="utf-8") as dosya:
                    for satis in Satis:
                        dosya.write(satis+"\n")
                print(f"kayıt{arayaEklenecekSatirNo} Nolu Sıraya Eklendi...")
            elif(altSecim=="6"):   
                print("Arama İşlemleri(Bul)-------")
                print("1 - tarih' e göre ara")
                print("2 - musteri' ye göre ara")
                print("3 - urun' ne göre ara")
                print("4 - adet' e göre ara ")
                print("5 - tutar' a göre ara")
                print("6 - Tümüne de ara ")
                araSecim=int (input("Arama seçiminiz:"))
                arananbilgi=input("Aranacak değeri giriniz:")
                if(araSecim>0 and araSecim<6):
                    satirNo=0
                    for satis in Satis:
                        parcalar=str(satis).split('-')
                        if(arananbilgi in parcalar[araSecim-1]):
                            satirNo+=1
                            print(f"{satirNo}) {satis}")
                    if(satirNo==0):
                        print("Aranan bilgi bulunamadı...")
                    else:
                        print(f"{satirNo} Adet kayıt bulundu...")
                elif(araSecim==6):
                    satirNo=0
                    for satis in Satis:
                        if(arananbilgi in satis):
                            satirNo+=1
                            print(f"{satirNo}) {satis}")
                    if(satirNo==0):
                        print("Aranan bilgi bulunamadı...")
                    else:
                        print(f"{satirNo} Adet kayıt bulundu...")
                else:
                    print("Yanlış Seçim...")
                input("Arama işlemi tamamlandı...Menü için entera basınız...")
            elif(altSecim=="7"):
                print("kayıtları Sıralama---------")
                print("1 - kalıcı Sırala ve Listele")
                print("2 - Geçici Sıralama ve Listele")
                siralamaSecim=input("Seçiminiz ").upper()
                if(siralamaSecim=="1"):
                    Satis.sort()
                    satirNo=1
                    with open("Satis.ha","w",encoding="utf-8") as dosya:
                        for satis in Satis:
                            dosya.write(satis+"\n")
                            print(f"{satirNo}) {satis.strip()}")
                            satirNo+=1
                    print("Kayıtlar Sirali olarak dosyaya yazıldı...")
                elif(siralamaSecim=="2"):
                    Satis_kopya=Satis[:]
                    Satis_kopya.sort()
                    satirNo=1
                    for satis in Satis_kopya:                            
                        print(f"{satirNo}) {satis.strip()}")
                        satirNo+=1
                    print("Kayıtlar Geçici olarak sıralandı ve ekrana yazdırıldı...")
                input("Menü için entera basınız...")
            elif(altSecim=="8"):
                print("---------Listeleme İşlemleri---------")
                print(" Dosyada kayıtlı Satis ---------")
                print("tarih-musteri-urun-adet-tutar-")
                satirNo=1
                for satir in Satis:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
            elif(altSecim=="9"):
                 break               
            elif(altSecim=="0"):
                exit()
            else:
                print("Yanlış seçim yaptınız tekrar deneyiniz...")
    elif(secim=="C" or secim=="Ç"):
         print("Çıkış yapıldı.")
    else:
        print("yanlış seçim!!!")