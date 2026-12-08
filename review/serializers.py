from rest_framework import serializers

from review.models import Review

class ReviewSerilazers(serializers.ModelSerializer):

    class Meta:

        model = Review

        fields = '__all__'

        read_only_fields = ["id","enrollment","created_at","updated_at"] 