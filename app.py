#pip install flask
from flask import Flask, jsonify, request,make_response

app = Flask(__name__)

businesses =[
    {
        "id":1,
        "name":"Star bucks",
        "town":"manchester",
        "rating":4,
        "review":[]
    },
    {
        "id":2,
        "name":"MCD",
        "town":"London",
        "rating":3,
        "review":[]
    }
]

@app.route('/business', methods=['GET'])
def welcome():
   return jsonify({"message":"welcome to bisinesses"})

@app.route('/all/businesses', methods=['GET'])
def getAllBusinesses():
    return jsonify({"Businesses": businesses})


@app.route('/api/get/one/business/<int:biz_id>', methods=['GET'])
def getOneBusinesses(biz_id):
    for biz in businesses:
        if biz["id"] == biz_id:
            return make_response(jsonify(biz),200)
    else:
        return make_response(jsonify({"Error":"Not found"}), 404)
    
if __name__=='__main__':
    app.run(debug=False, port = 5001)
