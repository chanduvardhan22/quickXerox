
import json

from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie

from customers.models import Customer


@ensure_csrf_cookie
def get_csrf_token(request):
    return JsonResponse({
        "message": "CSRF cookie set"
    })


def create_customer(request):

    if request.method != "POST":
        return JsonResponse(
            {"error": "Only POST method allowed"},
            status=405
        )

    try:
        data = json.loads(request.body)

        name = data.get("name", "").strip()
        mobile = data.get("mobile", "").strip()

        if len(name) < 2:
            return JsonResponse(
                {"error": "Enter a valid name"},
                status=400
            )

        if not mobile.isdigit() or len(mobile) != 10:
            return JsonResponse(
                {"error": "Enter a valid 10-digit mobile number"},
                status=400
            )

        customer = Customer.objects.create(
            name=name,
            mobile=mobile
        )

        return JsonResponse({
            "message": "Customer saved successfully!",
            "customer_id": customer.id,
            "name": customer.name
        }, status=201)

    except (json.JSONDecodeError, AttributeError):
        return JsonResponse(
            {"error": "Invalid request data"},
            status=400
        )

from django.db import transaction
from django.core.files.storage import default_storage
from django.views.decorators.http import require_POST

from customers.models import Customer
from .models import Order, UploadedFile, PrintDetails



@require_POST
def upload_document(request):
    name = request.POST.get("name", "").strip()
    mobile = request.POST.get("mobile", "").strip()
    document = request.FILES.get("document")

    # Get print preferences
    copies = request.POST.get("copies", "1")
    colour = request.POST.get("colour", "bw")
    side = request.POST.get("side", "single")
    pages = request.POST.get("pages", "all").strip()

    # Validate customer details
    if len(name) < 2:
        return JsonResponse({"error": "Enter a valid name"}, status=400)

    if not mobile.isdigit() or len(mobile) != 10:
        return JsonResponse({"error": "Enter a valid mobile number"}, status=400)

    # Validate document
    if not document:
        return JsonResponse({"error": "Please select a document"}, status=400)

    allowed_extensions = [".pdf", ".jpg", ".jpeg", ".png"]
    extension = document.name.lower().rsplit(".", 1)

    if len(extension) != 2 or "." + extension[-1] not in allowed_extensions:
        return JsonResponse({"error": "Only PDF, JPG and PNG files are allowed"}, status=400)

    if document.size > 10 * 1024 * 1024:
        return JsonResponse({"error": "File size must be below 10 MB"}, status=400)

    # Validate print preferences
    try:
        copies = int(copies)
    except ValueError:
        return JsonResponse({"error": "Invalid number of copies"}, status=400)

    if copies < 1 or copies > 100:
        return JsonResponse({"error": "Copies must be between 1 and 100"}, status=400)

    if colour not in ["bw", "colour"]:
        return JsonResponse({"error": "Invalid colour type"}, status=400)

    if side not in ["single", "double"]:
        return JsonResponse({"error": "Invalid print side"}, status=400)

    if not pages or len(pages) > 100:
        return JsonResponse({"error": "Invalid page range"}, status=400)

    # Save everything
    try:
        with transaction.atomic():
            customer = Customer.objects.create(
                name=name,
                mobile=mobile
            )

            order = Order.objects.create(customer=customer)

            uploaded_file = UploadedFile.objects.create(
                order=order,
                file=document
            )

            print_details = PrintDetails.objects.create(
                uploaded_file=uploaded_file,
                number_of_copies=copies,
                colour_type=colour,
                print_side=side,
                page_range=pages
            )

        return JsonResponse({
            "message": "Order created successfully!",
            "order_id": order.id,
            "customer_id": customer.id,
            "file_name": uploaded_file.file.name,
            "copies": print_details.number_of_copies,
            "colour": print_details.colour_type,
            "side": print_details.print_side,
            "pages": print_details.page_range
        }, status=201)

    except Exception as e:
        print("Order creation error:", e)
        return JsonResponse(
            {"error": "Unable to create order. Please try again."},
            status=500
        )

