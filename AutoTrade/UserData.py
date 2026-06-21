from mainheader import*

class User:
    def findMyData(self):

        payload = {
            'access_key': ACCESS_KEY,
            'nonce': str(uuid.uuid4())
        }

        jwt_token = jwt.encode(payload,SECRET_KEY)
        authorize_token = 'Bearer {}'.format(jwt_token)
        headers = {"Authorization": authorize_token}
        res = requests.get("https://api.upbit.com/v1/accounts", headers=headers)
        return res.json()
    