#pip install flask
from flask import Flask, jsonify, request,make_response
import uuid
from pymongo import MongoClient

app = Flask(__name__)


client = MongoClient("mongodb://localhost:27017")
db = client.Business
businesses = db.biz

@app.route('/business', methods=['GET'])
def welcome():
   return jsonify({"message":"welcome to businesses"})

@app.route('/all/businesses', methods=['GET'])
def getAllBusinesses():
    data_to_return = []

    page_num = request.args.get('pn' ,default=1,type=int)
    page_size = request.args.get('ps' ,default=10,type=int)
    page_start = (page_num - 1) *page_size


    try:
        business_Cursor = businesses.find().skip(page_start).limit(page_size)
        for bus in business_Cursor:
            bus['_id'] = str(bus['_id'])
            data_to_return.append(bus)
        return make_response(jsonify(data_to_return),200)
    except ConnectionError:
        return make_response(jsonify({"error":"No connection with MongoDB"}),500)
    
    except Exception as e:
        return make_response(jsonify({"error":"Internal Server error","details":str(e)}),500)
    

@app.route('/api/get/one/business/<int:biz_id>', methods=['GET'])
def getOneBusinesses(biz_id):
    for biz in businesses:
        if biz["id"] == biz_id:
            return make_response(jsonify(biz),200)
    else:
        return make_response(jsonify({"Error":"Not found"}), 404)

@app.route('/business', methods=['POST'])
def addBusiness():
    data = request.get_json()

    new_business ={
        "id":str(uuid.uuid4()),
        "name":data["name"],
        "town":data["town"],
        "rating":data.get("rating",0),
        "review":[]

    }
    businesses.append(new_business)
    return make_response(jsonify(new_business),200)
@app.route('/business/<int:biz_id>', methods=['DELETE'])
def deleteBusiness(biz_id):
    for biz in businesses:
        if biz["id"] ==biz_id:
            businesses.remove(biz)
            return make_response(jsonify({"message":"Business removed"}),200)
        return make_response(jsonify({"error":"business not found"}),404)
    
@app.route('/business/<int:biz_id>', methods=['PUT'])
def updateBusiness(biz_id):
    data = request.form

    for biz in businesses:
        if biz["id"] == biz_id:
            biz["name"] = data.get("name")
            biz["town"] = data.get("town")
            biz["rating"] = data.get("rating")
            return make_response(jsonify({"message":"successful"}),200)
        return make_response(jsonify({"error":"unsuccessful"}),404)
    
    
    




    
if __name__=='__main__':
    app.run(debug=True, port = 5001)

    
