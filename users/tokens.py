from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)


        token['username'] = user.username
        token['is_superuser'] = user.is_superuser
        token['is_customer'] = user.is_customer
        return token

    def validate(self, attrs):
        data = super().validate(attrs)


        data["username"] = self.user.username
        data["is_superuser"] = self.user.is_superuser
        data["is_customer"] = self.user.is_customer
        return data
