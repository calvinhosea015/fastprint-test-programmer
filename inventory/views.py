from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Produk, Kategori, Status
from .serializers import ProdukSerializer

def product_list(request):
    # Requirement #5: Only show "bisa dijual"
    products = Produk.objects.filter(status__nama_status='bisa dijual')
    return render(request, 'inventory/index.html', {'products': products})

def product_add(request):
    if request.method == "POST":
        # Requirement #7: Validation via Serializer
        serializer = ProdukSerializer(data=request.POST)
        if serializer.is_valid():
            serializer.save()
            messages.success(request, "Produk berhasil ditambah!")
            return redirect('product_list')
        else:
            messages.error(request, serializer.errors)
    
    context = {
        'kategoris': Kategori.objects.all(),
        'statuses': Status.objects.all(),
        'action': 'Tambah'
    }
    return render(request, 'inventory/form.html', context)

def product_edit(request, pk):
    product = get_object_or_404(Produk, pk=pk)
    if request.method == "POST":
        serializer = ProdukSerializer(product, data=request.POST)
        if serializer.is_valid():
            serializer.save()
            messages.success(request, "Produk berhasil diupdate!")
            return redirect('product_list')
        
    context = {
        'product': product,
        'kategoris': Kategori.objects.all(),
        'statuses': Status.objects.all(),
        'action': 'Edit'
    }
    return render(request, 'inventory/form.html', context)

def product_delete(request, pk):
    product = get_object_or_404(Produk, pk=pk)
    product.delete()
    messages.success(request, "Produk berhasil dihapus!")
    return redirect('product_list')