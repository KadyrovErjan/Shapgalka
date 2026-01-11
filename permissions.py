'''from rest_framework import permissions

class UserEdit(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.id == request.user.id:
            return True
        return False

class CheckUserOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'owner':
            return True
        return False


class CheckUserBuyer(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'client':
            return True
        return False


class MethodCheck(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user == obj.owner


class CheckPropertyEdit(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.seller == request.user:
            return True
        return False

'''
'''from rest_framework import permissions



from rest_framework import permissions


class CheckStatus(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.status == 'pro':
            return True
        if request.user.status == 'simple' and obj.status_movie == 'simple':
            return True
        return False


class CheckUserRating(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user == obj.user


def get_queryset(self):
    return Profile.objects.filter(id=self.request.user.id)
'''