from infrastructure.openai.openai_gateway import OpenAIGatewayImpl

class ChatController:
    def __init__(self):
        self.gateway = OpenAIGatewayImpl()
        
    
    def get_chat_response(self, input: str):
        response = self.gateway.get_response(input)
        return response
