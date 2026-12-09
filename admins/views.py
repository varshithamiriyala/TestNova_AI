import json
import logging

from django.shortcuts import render, HttpResponse
from django.contrib import messages
from users.models import AgenticRiskAssessment, UserRegistrationModel

logger = logging.getLogger(__name__)

# Create your views here.
def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        logger.info('Admin login attempt loginid=%s', usrid)
        if usrid == 'admin' and pswd == 'admin':
            logger.info('Admin login successful loginid=%s', usrid)
            return render(request, 'admins/AdminHome.html')

        else:
            logger.warning('Admin login failed loginid=%s', usrid)
            messages.success(request, 'Please Check Your Login Details')
    return render(request, 'AdminLogin.html', {})


def AdminHome(request):
    return render(request, 'admins/AdminHome.html')


def RegisterUsersView(request):
    data = UserRegistrationModel.objects.all()
    logger.info('Admin viewed registered users count=%s', data.count())
    return render(request,'admins/viewregisterusers.html',{'data':data})


def ActivaUsers(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        status = 'activated'
        updated = UserRegistrationModel.objects.filter(id=id).update(status=status)
        logger.info('Admin activated user user_id=%s updated=%s', id, updated)
        data = UserRegistrationModel.objects.all()
        return render(request,'admins/viewregisterusers.html',{'data':data})


def DeleteUser(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        deleted, _ = UserRegistrationModel.objects.filter(id=id).delete()
        logger.info('Admin deleted user user_id=%s deleted=%s', id, deleted)
        data = UserRegistrationModel.objects.all()
        return render(request,'admins/viewregisterusers.html',{'data':data})

