from django.http import HttpResponse
 

class SampleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
         response=self.get_response(request)
         return response
    
    def process_exception(self,request,exception):
         return HttpResponse("Currently We Are Facing Technical Issues,Please Try After Some Time")

       