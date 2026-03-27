def initiate_mpesa_payment(request, bill_id):
    """Initiate M-Pesa payment for a bill"""
    from .models import MPesaTransaction
    import uuid
    

    bill = get_object_or_404(Bill, pk=bill_id)
    
    if request.method == 'POST':
        if not phone:
            messages.error(request, 'Phone number is required for M-Pesa payment.')
            return redirect('myapp:bill_detail', pk=bill_id)
        transaction = MPesaTransaction.objects.create(
            bill=bill,
            patient_phone=phone,
            amount=amount,
            transaction_id=str(uuid.uuid4()),
            status='Pending'
        )
        
        messages.info(request, 'M-Pesa payment prompt sent to your phone. Please enter your M-Pesa PIN to complete the payment.')
        return redirect('myapp:mpesa_payment_status', transaction_id=transaction.id)
    
    context = {
        'bill': bill,
        'title': 'Pay with M-Pesa',
    }
    return render(request, 'mpesa_payment_form.html', context)
