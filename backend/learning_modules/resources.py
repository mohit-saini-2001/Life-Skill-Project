from flask import  request
from flask_restful import  Resource
from  backend.utils import (
    get_user_module_info
)
from  backend.models import Module
from backend.schemas import ModuleSchema

class UserModule(Resource):
    def get(self,id):
        module_id = request.args.get('module_id')
        return {
            "module_info":get_user_module_info(module_id,user_id=id)
        }

class ModuleSearch(Resource):
    def get(self):
        modules = Module.query.all()

        return ModuleSchema(many=True).dump(modules)