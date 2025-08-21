from rest_framework import serializers
from django.db import transaction
from .models import Product, Order, OrderItem, Supplier

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = "__all__"

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source="product.name")

    class Meta:
        model = OrderItem
        fields = ["product", "product_name", "quantity"]

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    order_items = OrderItemSerializer(many=True, write_only=True, source="items")  # frontend sends this

    customer = serializers.ReadOnlyField(source="customer.username")

    class Meta:
        model = Order
        fields = ["id", "customer", "created_at", "total_price", "items", "order_items"]

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items", [])
        request = self.context.get("request")
        user = request.user

        if not items_data:
            raise serializers.ValidationError("No items provided for the order.")

        order = Order.objects.create(customer=user, total_price=0)
        total = 0

        for item in items_data:
            product = Product.objects.select_for_update().get(id=item["product"].id)
            qty = item["quantity"]

            if product.stock_quantity < qty:
                raise serializers.ValidationError(
                    f"Not enough stock for {product.name}. Available: {product.stock_quantity}"
                )

            product.stock_quantity -= qty
            product.save()


            OrderItem.objects.create(order=order, product=product, quantity=qty)
            total += product.price * qty

        order.total_price = total
        order.save()
        return order
