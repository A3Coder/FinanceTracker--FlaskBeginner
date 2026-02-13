from flask import jsonify
class ResponseObj:
    def __init__(self, success: bool, status_code: int, message: str, data: dict | list = None):
        self.success = success
        self.status_code = status_code
        self.message = message
        self.data = data

    def to_dict(self):
        response = {
            'success': self.success,
            'status_code': self.status_code,
            'message': self.message
        }

        if self.data is not None:
            response['data'] = self.data

        return response