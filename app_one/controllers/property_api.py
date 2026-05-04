import json
import math
from odoo import http
from odoo.http import request
from urllib.parse import parse_qs


class PropertyApi(http.Controller):



    @http.route("/v1/proprety", methods=["POST"], type="http", auth="none", csrf=False)
    def property_post(self):
        try:
            args = request.httprequest.data.decode()
            val = json.loads(args)
            if not val.get('name'):
                return request.make_json_response({
                    'massage': 'name is required'
                }, status=400)
            res = request.env['proprety'].sudo().create(val)
            if res:
                return request.make_json_response({
                    'massage': 'create succ',
                    'id': res.id,
                }, status=201)
        except Exception as error:
            return request.make_json_response({
                'massage': 'error12'
            }, status=400)

    # @http.route("/v1/proprety", methods=["POST"], type="http", auth="none", csrf=False)
    # def property_post(self):
    #     try:
    #         args = request.httprequest.data.decode()
    #         val = json.loads(args)
    #         if not val.get('name'):
    #             return request.make_json_response({
    #                 'massage': 'name is required'
    #             }, status=400)
    #         # res = request.env['proprety'].sudo().create(val)
    #         cr = request.env.cr
    #         columns=','.join(val.keys())
    #         valus = ','.join(['%s']*len(val))
    #         query = f"""INSERT INTO proprety ({columns}) VALUES ({valus}) RETURNING id,name"""
    #         cr.execute(query,tuple(val.valus()))
    #         res = cr.fetchone()
    #         if res:
    #             return request.make_json_response({
    #                 "massage": 'create succ',
    #                 "id": res[0],
    #                 "name":res[1],
    #             }, status=201)
    #     except Exception as error:
    #         return request.make_json_response({
    #             'massage': 'error12'
    #         }, status=400)

    @http.route("/v1/property/update/<int:property_id>",methods=["PUT"],type="http",auth="none",csrf=False)
    def property_update(self,property_id):
        try:
            property_id = request.env['proprety'].sudo().search([('id','=',property_id)])
            if not property_id:
                return request.make_json_response({
                    'massage': 'id not valid'
                }, status=400)
            args = request.httprequest.data.decode()
            val = json.loads(args)
            property_id.write(val)
            return request.make_json_response({
                'massage':'update succ',
                'id':property_id.id
            },status=200)
        except Exception as error:
            return request.make_json_response({
                'massage': 'error12'
            }, status=400)


    @http.route("/v1/property/read/<int:property_id>",methods=["GET"],type="http",auth="none",csrf=False)
    def property_read(self,property_id):
        try:
            property_id = request.env['proprety'].sudo().search([('id','=',property_id)])

            if not property_id:
                return request.make_json_response({
                    'massage': 'id not valid'
                }, status=400)

            return request.make_json_response({
                'name': property_id.name,
                'id1': property_id.id1,
                'dt' : property_id.dt
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                'massage': 'error12'
            }, status=400)


    @http.route("/v1/property/delete/<int:property_id>",methods=["DELETE"],type="http",auth="none",csrf=False)
    def property_delete(self,property_id):
        try:
            property_id = request.env['proprety'].sudo().search([('id','=',property_id)])

            if not property_id:
                return request.make_json_response({
                    'massage': 'id not valid'
                }, status=400)

            property_id.unlink()
            return request.make_json_response({
                'massage': 'delete succ'

            }, status=200)
        except Exception as error:
            return request.make_json_response({
                'massage': 'error12'
            }, status=400)

    @http.route("/v1/property/getall",methods=["GET"],type="http",auth="none",csrf=False)
    def property_getall(self):
        try:
            property_ids = request.env['proprety'].sudo().search([])
            if not property_ids:
                return request.make_json_response({
                    'massage': 'id not valid'
                }, status=400)
            return request.make_json_response([{
                "name": property_id.name,
                "id1": property_id.id1,
                "dt": property_id.dt,
            } for property_id in property_ids], status=200)
        except Exception as error:
            return request.make_json_response({
                'massage': 'error12'
            }, status=400)

    @http.route("/v1/property/getfilter", methods=["GET"], type="http", auth="none", csrf=False)
    def property_getfilter(self):
        params = parse_qs(request.httprequest.query_string.decode('utf-8'))
        property_domain=[]
        if params.get('sel'):
            property_domain+=[('sel','=',params.get('sel')[0])]

        property_ids = request.env['proprety'].sudo().search(property_domain)
        return request.make_json_response([{
            "name": property_id.name,
            "id1": property_id.id1,
            "dt": property_id.dt,
        } for property_id in property_ids], status=200)

    @http.route("/v1/property/getall/pagenation", methods=["GET"], type="http", auth="none", csrf=False)
    def property_getall_pagenation(self):
        page=offset=None
        limit = 5
        params = parse_qs(request.httprequest.query_string.decode('utf-8'))
        if params.get('limit'):
            limit = int(params.get('limit')[0])
        if params.get('page'):
            page = int(params.get('page')[0])
        if page:
            offset = (page * limit) - limit

        property_domain=[]
        if params.get('sel'):
            property_domain += [('sel', '=', params.get('sel')[0])]

        property_ids = request.env['proprety'].sudo().search([],offset=offset,limit=limit,order='id DESC')
        property_count= request.env['proprety'].sudo().search_count([])

        # return request.make_json_response([{
        #     "name": property_id.name,
        #     "id1": property_id.id1,
        #     "dt": property_id.dt,
        # } for property_id in property_ids],pagenation_info={
        #     'page': page,
        #     'limit': limit,
        #     'pages': math.ceil(property_count / limit) if limit else 1,
        #     'count': property_count
        # }, status=200)
        return request.make_json_response({
            "properties": [{
                "name": property_id.name,
                "id1": property_id.id1,
                "dt": property_id.dt,
            } for property_id in property_ids],

            "page": page,
            "limit": limit,
            "pages": math.ceil(property_count / limit) if limit else 1,
            "count": property_count

        }, status=200)





