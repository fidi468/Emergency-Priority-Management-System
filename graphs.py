
import matplotlib.pyplot as plt
import os

xest_sayi = [1000, 10000, 100000]

siralanmis_elave = [0.001345, 0.020535, 0.678224]
topa_elave = [0.000543, 0.005244, 0.053078]

siralanmis_cixar = [0.000125, 0.002162, 0.014628]
topa_cixar = [0.002973, 0.042963, 0.658664]

xetti_axtaris = [0.019698, 0.176938, 1.928682]
hesh_axtaris = [0.000757, 0.000758, 0.000756]

os.makedirs("results", exist_ok=True)

def qrafik_yarat(ad, basliq, birinci, ikinci,
                  birinci_ad, ikinci_ad, y_oxu):
    plt.figure(figsize=(9, 5))

    plt.plot(xest_sayi, birinci, marker="o",
             label=birinci_ad)

    plt.plot(xest_sayi, ikinci, marker="s",
             label=ikinci_ad)

    plt.title(basliq)
    plt.xlabel("Xəstələrin sayı")
    plt.ylabel(y_oxu)
    plt.xscale("log")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"results/{ad}.png", dpi=300)
    plt.close()


qrafik_yarat(
    "elave_etme",
    "Xəstələrin növbəyə əlavə edilməsi",
    siralanmis_elave,
    topa_elave,
    "Sorted Array",
    "Max Heap",
    "Vaxt (saniyə)"
)

qrafik_yarat(
    "cixarilma",
    "Bütün xəstələrin növbədən çıxarılması",
    siralanmis_cixar,
    topa_cixar,
    "Sorted Array",
    "Max Heap",
    "Vaxt (saniyə)"
)

qrafik_yarat(
    "fin_axtarisi",
    "FIN üzrə xəstə axtarışı",
    xetti_axtaris,
    hesh_axtaris,
    "Linear Search",
    "Hash Table",
    "Vaxt (saniyə)"
)

print("3 qrafik uğurla yaradıldı!")
print("Qrafiklər results qovluğunda saxlanıldı.")
