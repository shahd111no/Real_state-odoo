from odoo import http

class Test(http.Controller):
    @http.route("/test/api", methods=["GET"] ,type='http', auth='none' , csrf=False)
    def test_api(self):
        print("test api")


    print("lollllllllllly")