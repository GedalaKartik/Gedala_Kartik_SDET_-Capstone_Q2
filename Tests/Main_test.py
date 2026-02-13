from Home_Page_Test import Home_Page_Test
from Theme_Page_Test import Theme_Page_Test


def test_fun(setupclose):
    driver = setupclose

    home = Home_Page_Test(driver)
    home.launchHomePage()
    assert home.getTitle() == "Blog Tool, Publishing Platform, and CMS – WordPress.org"
    home.clickExtend_Themes()

    theme = Theme_Page_Test(driver)
    theme.search_Themes()
    assert theme.verifyTheme()