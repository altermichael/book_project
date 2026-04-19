from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Loan
from .serializers import LoanSerializer

from rest_framework.permissions import IsAuthenticated


class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer
    permission_classes = [IsAuthenticated]


@api_view(['GET'])
def user_loans_summary(request):
    """A custom endpoint that lists all loans in the system."""
    loans = Loan.objects.filter(user=request.user) 
    serializer = LoanSerializer(loans, many=True)
    return Response(serializer.data)
