from selenium.webdriver.common.by import By


class LoginPage:


    def __init__(self, driver):
        self.driver = driver

    # LOCATERLAR
    username = (By.ID, "username")
    password = (By.ID, "password")
    login_butonu = (By.CSS_SELECTOR,"button.radius")
    mesaj = (By.CSS_SELECTOR,"div.flash")

    # doğru bilgiler
    dogru_kullanici_adi ="tomsmith"
    dogru_sifre = "SuperSecretPassword!"


    # yanlış bilgiler
    yanlis_kullanici_adi = "yanlışkullanıcı"
    yanlis_sifre ="yanlış şifre"


    # DOĞRU KULLANICI ADI + ŞİFRE
    def dogru_kullanici_adi_girisi(self):
        self.driver.find_element(*self.username).clear()
        self.driver.find_element(*self.username).send_keys(self.dogru_kullanici_adi)

    def yanlis_kullaniciadi(self):
        self.driver.find_element(*self.username).clear()
        self.driver.find_element(*self.username).send_keys(self.yanlis_kullanici_adi)


    def dogru_sifre_girisi(self):
        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(self.dogru_sifre)

    def yanlis_sifre_girisi(self):
        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(self.yanlis_sifre)


    def kayitol_butonuna_tıklayiniz(self):
        self.driver.find_element(*self.login_butonu).click()

    def basarili_mesaji_kontrol(self):
        return self.driver.find_element(*self.mesaj).text












































