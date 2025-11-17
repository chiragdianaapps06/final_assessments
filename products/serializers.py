from rest_framework import serializers
from .models import Product, Category, Order, OrderItem
from django.utils.text import slugify

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields = ["slug", "created_at", "updated_at"]

    def generate_unique_slug(self, name):
        base_slug = slugify(name)
        slug = base_slug
        counter = 1

        from products.models import Product
        while Product.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1

        return slug

    def create(self, validated_data):
        validated_data["slug"] = self.generate_unique_slug(validated_data["name"])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if "name" in validated_data:
            validated_data["slug"] = self.generate_unique_slug(validated_data["name"])
        return super().update(instance, validated_data)



# class OrderItemSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = OrderItem
#         fields = ["product", "quantity", "price", "subtotal"]


# class OrderSerializer(serializers.ModelSerializer):
#     items = OrderItemSerializer(many=True)

#     class Meta:
#         model = Order
#         fields = "__all__"
#         read_only_fields = ["order_number", "status", "total_amount", "ordered_at"]

#     def validate(self, data):
#         for item in data["items"]:
#             product = item["product"]
#             qty = item["quantity"]

#             if product.stock_quantity < qty:
#                 raise serializers.ValidationError(
#                     f"Insufficient stock for product: {product.name}"
#                 )

#         return data

#     def create(self, validated_data):
#         items_data = validated_data.pop("items")

#         order = Order.objects.create(**validated_data)

#         total = 0
#         for item in items_data:
#             product = item["product"]
#             qty = item["quantity"]
#             price = product.price
#             subtotal = qty * price

#             OrderItem.objects.create(
#                 order=order,
#                 product=product,
#                 quantity=qty,
#                 price=price,
#                 subtotal=subtotal,
#             )

#             total += subtotal

#         order.total_amount = total
#         order.save()

#         return order
from django.db import transaction

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["product", "quantity", "price", "subtotal"]
        read_only_fields = ["price", "subtotal"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = "__all__"
        read_only_fields = ["order_number", "status", "total_amount", "ordered_at"]

    # ----------------------------
    # 1️⃣ Validate Stock Before Create
    # ----------------------------
    def validate(self, data):
        for item in data["items"]:
            product = item["product"]
            qty = item["quantity"]

            if product.stock_quantity < qty:
                raise serializers.ValidationError(
                    f"Insufficient stock for product: {product.name}"
                )

        return data

    # ----------------------------
    # 2️⃣ Create Order + Items
    # ----------------------------
    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items")

        # Create Order (total_amount initially 0)
        order = Order.objects.create(
            **validated_data,
            total_amount=0   # Prevent NULL error
        )

        total_amount = 0

        # Create Order Items
        for item in items_data:
            product = item["product"]
            qty = item["quantity"]
            price = product.price
            subtotal = qty * price

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price=price,
                subtotal=subtotal,
            )

            total_amount += subtotal

        # Update order total
        order.total_amount = total_amount
        order.save()

        return order


class OrderExportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"