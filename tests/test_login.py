from pages.login_page import LoginPage


class TestLogin:

    def test_dogru_kullanici_dogru_sifre(self, driver):
        driver.get("https://the-internet.herokuapp.com/login")
        login_page = LoginPage(driver)

        login_page.dogru_kullanici_adi_girisi()
        login_page.dogru_sifre_girisi()
        login_page.kayitol_butonuna_tıklayiniz()

        assert "You logged into a secure area!" in login_page.basarili_mesaji_kontrol()

    def test_dogru_kullanici_yanlis_sifre(self, driver):
        driver.get("https://the-internet.herokuapp.com/login")
        login_page = LoginPage(driver)

        login_page.dogru_kullanici_adi_girisi()
        login_page.yanlis_sifre_girisi()
        login_page.kayitol_butonuna_tıklayiniz()

        assert "Your password is invalid!" in login_page.basarili_mesaji_kontrol()

    def test_yanlis_kullanici_dogru_sifre(self, driver):
        driver.get("https://the-internet.herokuapp.com/login")
        login_page = LoginPage(driver)

        login_page.yanlis_kullaniciadi()
        login_page.dogru_sifre_girisi()
        login_page.kayitol_butonuna_tıklayiniz()

        assert "Your username is invalid!" in login_page.basarili_mesaji_kontrol()









