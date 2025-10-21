from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoints for performing calculations.
    """
    result = 0.0

    def get(self, request):
        """
        Returns the current result of the calculator.
        """
        data = {'result': self.result}
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing parameters"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        if operation == 'addition':
            self.result = num1 + num2
            op_str = "+"
        elif operation == 'subtraction':
            self.result = num1 - num2
            op_str = "-"
        elif operation == 'multiplication':
            self.result = num1 * num2
            op_str = "*"
        elif operation == 'division':
            if num2 == 0:
                return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
            self.result = num1 / num2
            op_str = "/"
        elif operation == 'clear':
            self.result = 0.0
            op_str = "cleared"
            num1 = 0.0
            num2 = 0.0
        else:
            return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

        calculation = Calculation(num1=num1, num2=num2, operation=operation, result=self.result)
        serializer = CalculationSerializer(calculation)  # No need to validate since it is set

        if operation != 'clear':
          calculation.save()

        response_data = {
            "message": f"{num1} {op_str} {num2} = {self.result}",
            "result": self.result,
            "calculation": serializer.data if operation != 'clear' else None
        }

        return Response(response_data, status=status.HTTP_200_OK)