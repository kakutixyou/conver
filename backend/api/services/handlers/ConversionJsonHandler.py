"""教材用の変換Handler。既存Toの翻訳Handlerとは別物。"""
class ConversionJsonHandler:
    def __init__(self, recipe_manager): self.recipe_manager = recipe_manager
    async def handle(self, request):
        message = request if isinstance(request,str) else (request.get('message','') if isinstance(request,dict) else request.message)
        document = self.recipe_manager.convert(message)
        return 'knowledge_note', {'response_type':'knowledge_note','data':{'document':document,'preview':self.recipe_manager.preview(document)}}
