#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""ifElse learning. A small slice of the 15,090,671-branch experiment.

Run python3 ifelse.py "请帮我关闭厨房窗帘" or pipe one request per line.
The first 16 pages are copied verbatim. Everything else returns UNKNOWN.
"""
import argparse
import json
import sys
import zlib


def understand(text):
    # Same page number as the full version. Each branch still checks the whole string.
    number = zlib.crc32(text.encode("utf-8")) >> 15
    if number >= len(PAGES):
        return "UNKNOWN"
    return PAGES[number](text)


def rules_00000(text):
    if text == '主卫开窗器拉上吧':
        return [{"intent":"WINDOW_CLOSE","room":"主卫"}]
    elif text == '把卧室左帘给拉开啊':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"卧室"}]
    elif text == '请帮我关闭厨房窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"厨房"}]
    elif text == '麻烦你把次卧3布帘关':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"次卧3"}]
    elif text == '先帮我关掉浴室电风扇':
        return [{"intent":"FAN_OFF","room":"浴室"}]
    elif text == '把主卧的空调赶紧关下':
        return [{"intent":"AC_OFF","room":"主卧"}]
    elif text == '把儿童房晾衣架关闭呀':
        return [{"intent":"DRYING_RACK_UP","room":"儿童房"}]
    elif text == '洗衣房，请拉上布帘。':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"洗衣房"}]
    elif text == '请你帮我打开一下空调':
        return [{"intent":"AC_ON"}]
    elif text == '请把主卧2号的窗帘打开':
        return [{"intent":"CURTAIN_OPEN","room":"主卧2号"}]
    elif text == '麻烦打开1号次卧晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"1号次卧"}]
    elif text == '儿童房的纱帘帮我关闭吧':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '把主人房右帘拉开下好吗':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"主人房"}]
    elif text == '把主卫冷气机先打开下吧':
        return [{"intent":"AC_ON","room":"主卫"}]
    elif text == '把主卫的除湿机给开一下':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卫"}]
    elif text == '把主卫空调关闭一下好吗':
        return [{"intent":"AC_OFF","room":"主卫"}]
    elif text == '立刻请关闭客厅的加湿器':
        return [{"intent":"HUMIDIFIER_OFF","room":"客厅"}]
    elif text == '麻烦你把主卫的布帘关上':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"主卫"}]
    elif text == '帮我关一下1号厨房右帘吧':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"1号厨房"}]
    elif text == '给我关闭1号工作室的窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"1号工作室"}]
    elif text == '请你打开一下书房1的右帘':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"书房1"}]
    elif text == '请开一下2号书房的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"2号书房"}]
    elif text == '储物间里面的空调机先打开':
        return [{"intent":"AC_ON","room":"储物间"}]
    elif text == '儿童房的电扇给我关闭一下':
        return [{"intent":"FAN_OFF","room":"儿童房"}]
    elif text == '可以把厨房的电视给关掉吗':
        return [{"intent":"TV_OFF","room":"厨房"}]
    elif text == '工作室的新风机现在关闭下':
        return [{"intent":"VENTILATOR_OFF","room":"工作室"}]
    elif text == '帮我立刻开一下次卧加湿器':
        return [{"intent":"HUMIDIFIER_ON","room":"次卧"}]
    elif text == '把卫生间布窗帘拉开好不好':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"卫生间"}]
    elif text == '次卧的风扇现在关闭一下吧':
        return [{"intent":"FAN_OFF","room":"次卧"}]
    elif text == '给我关闭下客厅的电风扇吧':
        return [{"intent":"FAN_OFF","room":"客厅"}]
    elif text == '麻烦你帮我把主卫纱帘拉上':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"主卫"}]
    elif text == '麻烦给我关上阳台新风机组':
        return [{"intent":"VENTILATOR_OFF","room":"阳台"}]
    elif text == '浴室的纱窗帘给我拉开一下吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"浴室"}]
    elif text == '给客卫的空气净化机先开好吗':
        return [{"intent":"AIR_PURIFIER_ON","room":"客卫"}]
    elif text == '能不能给我关儿童房的新风机':
        return [{"intent":"VENTILATOR_OFF","room":"儿童房"}]
    elif text == '请帮我赶紧把厨房的纱帘开吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"厨房"}]
    elif text == '赶紧请打开卫生间的电风扇吧':
        return [{"intent":"FAN_ON","room":"卫生间"}]
    elif text == '餐厅的左边的窗帘给我拉开下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"餐厅"}]
    elif text == '马上就帮我关闭卧室的风扇吧':
        return [{"intent":"FAN_OFF","room":"卧室"}]
    elif text == '马上就帮我把工作室电风扇关':
        return [{"intent":"FAN_OFF","room":"工作室"}]
    elif text == '麻烦你把主卫那边空调给开启':
        return [{"intent":"AC_ON","room":"主卫"}]
    elif text == '麻烦现在开一下工作室的右帘':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"工作室"}]
    elif text == '客房的空气清新机，现在关闭吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"客房"}]
    elif text == '客用卫生间的窗帘能帮我打开吗':
        return [{"intent":"CURTAIN_OPEN","room":"客用卫生间"}]
    elif text == '立刻请帮我把次卧的加湿器开吧':
        return [{"intent":"HUMIDIFIER_ON","room":"次卧"}]
    elif text == '能不能给我把卧室的风扇开一下':
        return [{"intent":"FAN_ON","room":"卧室"}]
    elif text == '请帮我这会儿把浴室窗帘拉开吧':
        return [{"intent":"CURTAIN_OPEN","room":"浴室"}]
    elif text == '请把厨房的左边窗帘给关闭一下':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '麻烦帮我先把主卧的晾衣架打开':
        return [{"intent":"DRYING_RACK_DOWN","room":"主卧"}]
    elif text == '请帮我把主人房2号的新风机给关':
        return [{"intent":"VENTILATOR_OFF","room":"主人房2号"}]
    elif text == '帮我把主卧的空调机给我关一下吧':
        return [{"intent":"AC_OFF","room":"主卧"}]
    elif text == '帮我把卧室的空气净化器关上一下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"卧室"}]
    elif text == '帮我把客厅的右边的窗帘现在关闭':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '方便的话把卧室的新风机关闭一下':
        return [{"intent":"VENTILATOR_OFF","room":"卧室"}]
    elif text == '请帮我把儿童房除湿机给打开下吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"儿童房"}]
    elif text == '帮个忙，请关闭餐厅1的空气清新机':
        return [{"intent":"AIR_PURIFIER_OFF","room":"餐厅1"}]
    elif text == '办公室的新风设备帮我关闭一下好吗':
        return [{"intent":"VENTILATOR_OFF","room":"办公室"}]
    elif text == '儿童房5的空气清新机，给我关闭一下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"儿童房5"}]
    elif text == '先打开卫生间风扇再关闭主人房开窗器':
        return [{"intent":"FAN_ON","room":"卫生间"},{"intent":"WINDOW_CLOSE","room":"主人房"}]
    elif text == '现在就请帮我把书房空气净化器关一下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"书房"}]
    elif text == 'Set the brightness to 63 in the garage for the light.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":63}]
    elif text == 'Adjust the dehumidifier intensity to 54 in the garage.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"garage","value":54}]
    elif text == '帮我打开主卧窗帘，接着关闭工作室布帘':
        return [{"intent":"CURTAIN_OPEN","room":"主卧"},{"intent":"CLOTH_CURTAIN_CLOSE","room":"工作室"}]
    elif text == '帮我打开客厅电视，接着关闭客卫电视机':
        return [{"intent":"TV_ON","room":"客厅"},{"intent":"TV_OFF","room":"客卫"}]
    elif text == 'update the aromatherapy interval to 2400 in the balcony':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":2400}]
    elif text == 'Adjust the curtains in the living room to the 52 position.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":52}]
    elif text == 'Increase the intensity of the dehumidifier to 57% in the bathroom.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"bathroom","value":57}]
    elif text == '请先打开主人房空气净化器，再关闭儿童房加湿器':
        return [{"intent":"AIR_PURIFIER_ON","room":"主人房"},{"intent":"HUMIDIFIER_OFF","room":"儿童房"}]
    elif text == 'set the intensity to 20 in the bathroom for the aromatherapy device':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"bathroom","value":20}]
    elif text == 'Adjust the brightness of the light in the corridor to seventy-five%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":75}]
    elif text == 'Adjust the intensity of the humidifier on the balcony to seventeen%.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"balcony","value":17}]
    elif text == 'Set the brightness of the light in the store room to increase by 57%':
        return [{"delta":57,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"}]
    elif text == 'Increase the aromatherapy interval in the storage room by 28 seconds.':
        return [{"delta":28,"intent":"AROMATHERAPY_SET_INTERVAL","room":"storage room"}]
    elif text == 'Set the interval to forty-nine in the master bedroom for aromatherapy.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":49}]
    elif text == 'set the intensity of the aromatherapy device in the living room to 30%':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":30}]
    elif text == 'Adjust the intensity of the dehumidifiers to fifty-six in the store room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":56}]
    elif text == 'Increase the intensity of the humidifier in the study room by 41% and close the curtain.':
        return [{"delta":41,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"CURTAIN_CLOSE"}]
    elif text == 'Turn off the lights and set the temperature of the heating system to 27 in the bathroom.':
        return [{"intent":"LIGHT_OFF"},{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":27}]
    elif text == 'Increase the intensity of the aromatherapy device by forty-two percent in the store room.':
        return [{"delta":42,"intent":"AROMATHERAPY_SET_INTENSITY","room":"store room"}]
    elif text == 'Set the brightness of the light in the foyer to 50, turn off the heating in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":50},{"intent":"HEATING_OFF","room":"study room"}]
    elif text == 'Turn off the air purifiers in the garage, adjust the curtain to 60 degrees in the study room.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"garage"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":60}]
    elif text == 'Set the interval of the aromatherapy on the balcony to 20 and turn off the fan in the kitchen.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":20},{"intent":"FAN_OFF","room":"kitchen"}]
    elif text == 'Turn off the lights in the guest bedroom, set the air conditioner in the guest bedroom to dry mode.':
        return [{"intent":"LIGHT_OFF","room":"guest bedroom"},{"intent":"AC_SET_MODE","room":"guest bedroom","value":"dry"}]
    elif text == 'Turn on the aromatherapy device and reduce the brightness of the light in the kitchen by 20 percent.':
        return [{"intent":"AROMATHERAPY_ON"},{"delta":-20,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Set the air conditioner temperature in the living room to 25 and turn on the light in the living room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":25},{"intent":"LIGHT_ON","room":"living room"}]
    elif text == 'Dim the lights in the living room by 30% and increase the brightness of the light by 25% in the garage.':
        return [{"delta":-30,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"delta":25,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == 'Set the air conditioner swing mode to auto in the master bedroom, and stop the media player on the balcony.':
        return [{"intent":"AC_SET_SWING","room":"master bedroom","value":"auto"},{"intent":"MEDIA_PLAYER_STOP","room":"balcony"}]
    elif text == 'Turn on the heating in the study room, increase the intensity of the dehumidifier by 6% in the dining room.':
        return [{"intent":"HEATING_ON","room":"study room"},{"delta":6,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Lower the air conditioner temperature in the master bedroom to 25 degrees and open the blinds in the garage.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":25},{"intent":"BLINDS_OPEN","room":"garage"}]
    elif text == 'Set the intensity of the humidifier to 30 in the store room, adjust the curtain in the study room to 20 degrees.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":30},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":20}]
    elif text == 'Change the dehumidifiers in the study room to sleep mode and set the air conditioner mode in the study room to heat.':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"study room","value":"sleep"},{"intent":"AC_SET_MODE","room":"study room","value":"heat"}]
    elif text == 'Set the brightness of the light to 40 in the master bedroom, set the brightness of the light to 0 in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":40},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":0}]
    elif text == 'Set the brightness of the light to 70 in the living room, and set the brightness of the light in the bathroom to 20.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":70},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":20}]
    elif text == 'Increase the curtain degree by 90% in the living room and increase the volume of the media player in the garage by 23%.':
        return [{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"delta":23,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Lower the air conditioner temperature by 8 degrees in the master bedroom and turn off the humidifier in the study room.':
        return [{"delta":-8,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"HUMIDIFIER_OFF","room":"study room"}]
    elif text == 'Set the fan swing to the middle in the master bedroom, set the heating temperature to 30 degrees in the master bedroom.':
        return [{"intent":"FAN_SET_SWING","room":"master bedroom","value":"middle"},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":30}]
    elif text == 'Adjust the heating temperature in the bathroom to 27 and lower the intensity of the dehumidifier by 17% in the store room.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":27},{"delta":-17,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Set the intensity of the dehumidifier in the master bedroom to 50% and set the light brightness to 10 in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":50},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":10}]
    elif text == 'Set the intensity of the dehumidifiers to 70 in the living room, increase the intensity of the aromatherapy in the foyer by 44%.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":70},{"delta":44,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Set the temperature to 27 degrees in the guest bedroom for the air conditioner and close the curtain in the guest bedroom fully.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":27},{"intent":"CURTAIN_CLOSE","room":"guest bedroom"}]
    elif text == 'Adjust the intensity of the aromatherapy to 60 in the living room and increase the brightness of the light in the kitchen by 33%.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":60},{"delta":33,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Increase the humidifier intensity in the study room to 20 and set the intensity of the aromatherapy device on the balcony to 74%.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":20},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":74}]
    elif text == 'Increase the intensity of the humidifier in the store room by 59 percent and raise the curtains in the living room by 60 percent.':
        return [{"delta":59,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"},{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"living room"}]
    elif text == 'Set the brightness of the lights in the bathroom to 90% and increase the intensity of the aromatherapy by 44 percent in the foyer.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":90},{"delta":44,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Set the curtain in the guest bedroom to 20 degrees and decrease the temperature of the heating by 64 degrees in the guest bedroom.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":20},{"delta":-64,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Set the mode to sleep in the store room for the dehumidifiers and decrease the air conditioner swing level by 2 in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"store room","value":"sleep"},{"delta":-2,"intent":"AC_SET_SWING","room":"master bedroom"}]
    elif text == 'Increase the volume of the media player on the balcony by 45 percent, decrease the brightness of the light by 13% in the guest bedroom.':
        return [{"delta":45,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":-13,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Lower the heating temperature in the study room by 54 degrees, increase the air conditioner temperature by 1 degree in the living room.':
        return [{"delta":-54,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"delta":1,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Set the intensity of the dehumidifiers to 20% in the guest bedroom and raise the volume of the media player in the master bedroom by 78%.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":20},{"delta":78,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Increase the brightness of the light on the balcony by 4 percent, set the air conditioner temperature to 28 degrees in the master bedroom.':
        return [{"delta":4,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":28}]
    elif text == 'Set the temperature to 17 degrees for the air conditioner in the study room and increase the humidifier intensity to 10 in the store room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":17},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":10}]
    elif text == 'Adjust the intensity of the aromatherapy device to 70 in the living room and lower the heating temperature to 28 degrees in the living room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":70},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":28}]
    elif text == 'Set the intensity of the humidifier to 100% in the master bedroom, and set the air conditioner temperature in the living room to 23 degrees.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":100},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":23}]
    elif text == 'Lower the heating temperature to 27 degrees in the bathroom, and increase the interval of the aromatherapy device by 44 seconds in the foyer.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":27},{"delta":44,"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer"}]
    elif text == 'Set the brightness of the light in the guest bedroom to 60 and increase the temperature of the air conditioner in the living room by 1 degree.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":60},{"delta":1,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Decrease the intensity of the aromatherapy in the guest bedroom by 52 percent and increase the volume of the media player by 38% in the garage.':
        return [{"delta":-52,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"},{"delta":38,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the intensity of the aromatherapy device to 100 in the balcony, decrease the interval of the aromatherapy by 15 seconds in the living room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":100},{"delta":-15,"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room"}]
    elif text == 'Set the interval of the aromatherapy in the master bedroom to 60 minutes, increase the intensity of the humidifier in the living room by 12 percent.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":3600},{"delta":12,"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room"}]
    elif text == 'Decrease the temperature of the heating by 21 degrees in the master bedroom and raise the intensity of the humidifier in the study room by 35 percent.':
        return [{"delta":-21,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"delta":35,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Increase the intensity of the humidifier by 57% in the living room and raise the temperature of the air conditioner in the master bedroom by 28 degree.':
        return [{"delta":57,"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room"},{"delta":28,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Adjust the fan in the dining room to middle swing, turn off the lights, increase the intensity of the humidifier to 80 in the store room, and set the intensity of the aromatherapy device to 80 in the foyer.':
        return [{"intent":"FAN_SET_SWING","room":"dining room","value":"middle"},{"intent":"LIGHT_OFF"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":80},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":80}]
    elif text == 'Decrease the temperature of the air conditioner in the living room by 2 degree, set the light brightness on the balcony to 33, increase the aromatherapy interval by 49 seconds in the master bedroom, and turn on the air purifiers in the garage.':
        return [{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":33},{"delta":49,"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom"},{"intent":"AIR_PURIFIER_ON","room":"garage"}]
    elif text == 'Increase the temperature of the air conditioner in the guest bedroom by 12 degrees, turn on the dehumidifier in the master bedroom, increase the brightness of the light by 1% in the kitchen, and adjust the aromatherapy interval in the foyer to 60.':
        return [{"delta":12,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"DEHUMIDIFIER_ON","room":"master bedroom"},{"delta":1,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer","value":60}]
    elif text == 'Decrease the intensity of the humidifier by 65%, set the curtains in the living room to 0 degrees, raise the curtain in the study room by 30 percent, turn off the air purifiers in the dining room, and increase the brightness of the light by 17% in the store room.':
        return [{"delta":-65,"intent":"HUMIDIFIER_SET_INTENSITY"},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":0},{"delta":30,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"AIR_PURIFIER_OFF","room":"dining room"},{"delta":17,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"}]
    elif text == 'Increase the fan speed by 2 levels in the guest bedroom, turn off the heating in the bathroom, increase the brightness of the light on the balcony by 43 percent, turn off the air conditioner, and increase the temperature of the heating in the study room by 12 degree.':
        return [{"delta":2,"intent":"FAN_SET_SPEED","room":"guest bedroom"},{"intent":"HEATING_OFF","room":"bathroom"},{"delta":43,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"intent":"AC_OFF"},{"delta":12,"intent":"HEATING_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Stop the vacuum robot, set the intensity of the dehumidifier to 150 in the store room, adjust the brightness of the light to 20 in the study room, lower the fan swing down in the kitchen, turn on the heating in the living room, adjust the air conditioner temperature to 27 in the study room, and set the curtains in the study room to 70 degrees.':
        return [{"intent":"ROBOT_VACUUM_STOP"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":150},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":20},{"intent":"FAN_SET_SWING","room":"kitchen","value":"down"},{"intent":"HEATING_ON","room":"living room"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":27},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":70}]
    elif text == 'Decrease the aromatherapy interval by 46 seconds in the corridor, set the brightness of the dining room lights to 17, set the intensity of the aromatherapy in the living room to 26%, raise the curtain by 100 percent in the master bedroom, set the intensity of the aromatherapy on the balcony to 86, and increase the volume of the media player in the living room to 60.':
        return [{"delta":-46,"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":17},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":26},{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":86},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":60}]
    elif text == 'Raise the volume of the media player by 88 percent in the garage, adjust the interval of the aromatherapy to 20 in the master bedroom, lower the air conditioner temperature in the master bedroom by 8 degree, increase the intensity of the dehumidifiers in the master bedroom to 40, switch the air purifiers to sleep mode in the garage, and set the brightness of the lights in the bathroom to 80%.':
        return [{"delta":88,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":20},{"delta":-8,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":40},{"intent":"AIR_PURIFIER_SET_MODE","room":"garage","value":"sleep"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":80}]
    elif text == 'Set the intensity of the dehumidifiers in the master bedroom to 0 percent, increase the curtain on the balcony by 40 percent, adjust the aromatherapy interval to 50 minutes in the master bedroom, increase the air conditioner temperature by 10 degrees in the study room, adjust the media player volume to 50 in the living room, raise the curtain by 90% in the study room, and set the humidifier intensity to 30% in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":0},{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"balcony"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":3000},{"delta":10,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":50},{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":30}]
    return "UNKNOWN"

def rules_00001(text):
    if text == '餐厅的布帘合上呀':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"餐厅"}]
    elif text == '把书房布帘先给拉上':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"书房"}]
    elif text == '给客卧新风机先关掉':
        return [{"intent":"VENTILATOR_OFF","room":"客卧"}]
    elif text == '请把卧室里电视打开':
        return [{"intent":"TV_ON","room":"卧室"}]
    elif text == '关掉办公室里的除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"办公室"}]
    elif text == '帮我关闭餐厅里的布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"餐厅"}]
    elif text == '给书房的除湿机开下吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"书房"}]
    elif text == '给我立刻打开次卧布帘':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"次卧"}]
    elif text == '请赶紧开客卧的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"客卧"}]
    elif text == '请把2号浴室新风机给开':
        return [{"intent":"VENTILATOR_ON","room":"2号浴室"}]
    elif text == '麻烦关闭4号办公室纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"4号办公室"}]
    elif text == '卧室晾衣机帮我升一下吧':
        return [{"intent":"DRYING_RACK_UP","room":"卧室"}]
    elif text == '厨房的抽湿机，现在开吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"厨房"}]
    elif text == '帮忙把客厅那边右帘拉上':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '帮我先打开下主卧除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卧"}]
    elif text == '立刻麻烦打开浴室电视吧':
        return [{"intent":"TV_ON","room":"浴室"}]
    elif text == '给我把客卫纱帘给关一下':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"客卫"}]
    elif text == '儿童房1里面的空调机开吧':
        return [{"intent":"AC_ON","room":"儿童房1"}]
    elif text == '打开一下3号儿童房的风扇':
        return [{"intent":"FAN_ON","room":"3号儿童房"}]
    elif text == '把厨房1号的左帘打开一下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"厨房1号"}]
    elif text == '工作室那里的电视机关一下':
        return [{"intent":"TV_OFF","room":"工作室"}]
    elif text == '拜托把卫生间的窗帘打开吧':
        return [{"intent":"CURTAIN_OPEN","room":"卫生间"}]
    elif text == '玄关布帘呢，麻烦拉上一下':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"玄关"}]
    elif text == '给卫生间电风扇先关上好吗':
        return [{"intent":"FAN_OFF","room":"卫生间"}]
    elif text == '能不能把浴室风扇给开一下':
        return [{"intent":"FAN_ON","room":"浴室"}]
    elif text == '请先把客厅的电视给关一下':
        return [{"intent":"TV_OFF","room":"客厅"}]
    elif text == '请把客卧右侧窗帘现在拉开':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"客卧"}]
    elif text == '请把客卫的电视机先关闭下':
        return [{"intent":"TV_OFF","room":"客卫"}]
    elif text == '请把餐厅除湿器给我关了吧':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"餐厅"}]
    elif text == '这会儿帮忙开儿童房电风扇':
        return [{"intent":"FAN_ON","room":"儿童房"}]
    elif text == '儿童房1那台加湿机，给我开':
        return [{"intent":"HUMIDIFIER_ON","room":"儿童房1"}]
    elif text == '客卫3的加湿机给我开启一下':
        return [{"intent":"HUMIDIFIER_ON","room":"客卫3"}]
    elif text == '帮我把卫生间3的布帘关上吧':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"卫生间3"}]
    elif text == '把客卫3这边的纱窗帘打开吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卫3"}]
    elif text == '请拉上一下主人房1号的左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"主人房1号"}]
    elif text == '可以帮我把主卫的空调给开启':
        return [{"intent":"AC_ON","room":"主卫"}]
    elif text == '帮我把儿童房的空调关闭一下':
        return [{"intent":"AC_OFF","room":"儿童房"}]
    elif text == '给我开启一下储物间的除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"储物间"}]
    elif text == '请把卧室的布帘赶紧拉开一下':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"卧室"}]
    elif text == '赶紧帮忙关闭一下儿童房电视':
        return [{"intent":"TV_OFF","room":"儿童房"}]
    elif text == '请帮我开1号次卧的空气净化器':
        return [{"intent":"AIR_PURIFIER_ON","room":"1号次卧"}]
    elif text == '帮我这会儿关闭办公室的左帘吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"办公室"}]
    elif text == '给我把办公室的空净关一下好吗':
        return [{"intent":"AIR_PURIFIER_OFF","room":"办公室"}]
    elif text == '请先关闭一下，洗衣房的晾衣架':
        return [{"intent":"DRYING_RACK_UP","room":"洗衣房"}]
    elif text == '请把客卧除湿机现在开一下好吗':
        return [{"intent":"DEHUMIDIFIER_ON","room":"客卧"}]
    elif text == '请把客卫里的空气净化器打开。':
        return [{"intent":"AIR_PURIFIER_ON","room":"客卫"}]
    elif text == '马上就帮我关厨房的空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"厨房"}]
    elif text == '麻烦关一下浴室的新风机，谢谢':
        return [{"intent":"VENTILATOR_OFF","room":"浴室"}]
    elif text == '方便的话请关闭主人房1的电视机':
        return [{"intent":"TV_OFF","room":"主人房1"}]
    elif text == '帮我把卫生间的窗户给我关闭一下':
        return [{"intent":"WINDOW_CLOSE","room":"卫生间"}]
    elif text == '帮我立刻把次卧的空气净化器打开':
        return [{"intent":"AIR_PURIFIER_ON","room":"次卧"}]
    elif text == '请把主人房晾衣机给我降一下好吗':
        return [{"intent":"DRYING_RACK_DOWN","room":"主人房"}]
    elif text == '麻烦你把主人房开窗器赶紧开一下':
        return [{"intent":"WINDOW_OPEN","room":"主人房"}]
    elif text == '麻烦帮我把客卫的除湿机关一下吧':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"客卫"}]
    elif text == '请先打开书房窗户，再关闭餐厅风扇':
        return [{"intent":"WINDOW_OPEN","room":"书房"},{"intent":"FAN_OFF","room":"餐厅"}]
    elif text == 'Reduce the lights brightness in the foyer by 24%.':
        return [{"delta":-24,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == '麻烦你给儿童房的加湿机打开一下好吗':
        return [{"intent":"HUMIDIFIER_ON","room":"儿童房"}]
    elif text == 'Adjust the aromatherapy intensity in the foyer to 86%.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":86}]
    elif text == 'Increase the aromatherapy intensity to 34 on the balcony.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":34}]
    elif text == '麻烦你把儿童房的电视机现在关闭一下好吗':
        return [{"intent":"TV_OFF","room":"儿童房"}]
    elif text == 'raise the curtain position by 60 percent in the store room':
        return [{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"store room"}]
    elif text == 'reduce the intensity of the aromatherapy by 13% in the bathroom':
        return [{"delta":-13,"intent":"AROMATHERAPY_SET_INTENSITY","room":"bathroom"}]
    elif text == '把书房的电视关闭，然后把书房的右边窗帘关闭':
        return [{"intent":"TV_OFF","room":"书房"},{"intent":"RIGHT_CURTAIN_CLOSE","room":"书房"}]
    elif text == 'Adjust the study room air conditioner temperature to 19 degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":19}]
    elif text == 'turn up the intensity of the dehumidifier in the bathroom to 60%':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"bathroom","value":60}]
    elif text == 'Increase the media player volume by seventy-two% in the corridor.':
        return [{"delta":72,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"corridor"}]
    elif text == 'Increase the aromatherapy intensity by 14 percent in the corridor.':
        return [{"delta":14,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"}]
    elif text == 'set the curtain degree to 10 on the guest bedroom for the curtains':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":10}]
    elif text == 'Adjust the volume to 24 in the master bedroom for the media player.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":24}]
    elif text == 'Adjust the water heater temperature in the kitchen to ninety-two degrees.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":92}]
    elif text == 'Reduce the volume of the media player in the study room by eighty-seven%.':
        return [{"delta":-87,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"study room"}]
    elif text == 'Pause the media player in the garage and set the curtains to 10 degrees in the study room.':
        return [{"intent":"MEDIA_PLAYER_PAUSE","room":"garage"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":10}]
    elif text == 'Set the air purifiers in the store room to sleep mode, close the blinds in the dining room.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"store room","value":"sleep"},{"intent":"BLINDS_CLOSE","room":"dining room"}]
    elif text == 'Set the aromatherapy intensity to 20 on the balcony and close the blinds in the dining room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":20},{"intent":"BLINDS_CLOSE","room":"dining room"}]
    elif text == 'Set the brightness of the lights to 80% in the kitchen and close the garage door in the garage.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":80},{"intent":"GARAGE_DOOR_CLOSE","room":"garage"}]
    elif text == 'Turn off the light, and increase the intensity of the dehumidifier to 60% in the master bedroom.':
        return [{"intent":"LIGHT_OFF"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":60}]
    elif text == 'Turn on the light in the study room and change the water heater temperature to 45 in the kitchen.':
        return [{"intent":"LIGHT_ON","room":"study room"},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":45}]
    elif text == 'Decrease the brightness of the light in the study room by 56%, turn off the fan in the study room.':
        return [{"delta":-56,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"FAN_OFF","room":"study room"}]
    elif text == 'Decrease the brightness of the lights in the dining room by 99% and turn off the living room lights.':
        return [{"delta":-99,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"intent":"LIGHT_OFF","room":"living room"}]
    elif text == 'Adjust the intensity of the aromatherapy in the corridor to 30% and turn on the light in the kitchen.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":30},{"intent":"LIGHT_ON","room":"kitchen"}]
    elif text == 'Adjust the brightness of the light in the dining room to 33 and turn off the fan in the guest bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":33},{"intent":"FAN_OFF","room":"guest bedroom"}]
    elif text == 'Set the curtain in the study room to 80 degrees, increase the curtain degree by 60% in the guest bedroom.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":80},{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Set the curtain degree to 70 in the living room, decrease the brightness of the light in the garage by 63%.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":70},{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == 'Set the light brightness to 35% in the study room and set the humidifier intensity to 0 in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":35},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":0}]
    elif text == 'Set the curtain in the study room to 80 degrees, set the intensity of the humidifier to 70 in the study room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":80},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":70}]
    elif text == 'Decrease the intensity of the dehumidifier by 20% in the store room, turn off the heating in the master bedroom.':
        return [{"delta":-20,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"},{"intent":"HEATING_OFF","room":"master bedroom"}]
    elif text == 'Increase the brightness of the light by 1 percent in the guest bedroom and pause the media player in the garage.':
        return [{"delta":1,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_PAUSE","room":"garage"}]
    elif text == 'Set the humidifier in the guest bedroom to sleep mode, and set the brightness of the light to 10 in the bathroom.':
        return [{"intent":"HUMIDIFIER_SET_MODE","room":"guest bedroom","value":"sleep"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":10}]
    elif text == 'Close the blinds in the garage and decrease the intensity of the aromatherapy in the master bedroom by 57 percent.':
        return [{"intent":"BLINDS_CLOSE","room":"garage"},{"delta":-57,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Increase the light brightness by 85% in the garage and set the brightness of the lights in the master bedroom to 0.':
        return [{"delta":85,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":0}]
    elif text == 'Set the intensity of the aromatherapy in the corridor to 60, set the brightness of the light in the corridor to 80.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":60},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":80}]
    elif text == 'Increase the heating temperature in the master bedroom by 28 degrees and raise the curtain to 30% in the living room.':
        return [{"delta":28,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":30}]
    elif text == 'Set the brightness of the light to 100 in the living room, set the interval of the aromatherapy in the corridor to 20.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":100},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor","value":20}]
    elif text == 'Set the curtain degree to 40 in the study room, and set the fan speed to high for the air purifiers in the study room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":40},{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"study room","value":"high"}]
    elif text == 'Set the degree of the curtain to 10 in the study room and set the temperature of the water heater to 35 in the kitchen.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":10},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":35}]
    elif text == 'Turn on the humidifier in the guest bedroom, and decrease the air conditioner temperature in the living room by 7 degrees.':
        return [{"intent":"HUMIDIFIER_ON","room":"guest bedroom"},{"delta":-7,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Decrease the intensity of the aromatherapy device by 6 percent in the living room and turn on the fan in the guest bedroom.':
        return [{"delta":-6,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"},{"intent":"FAN_ON","room":"guest bedroom"}]
    elif text == 'Set the fan to auto mode in the guest bedroom, decrease the intensity of the dehumidifiers in the store room by 30 percent.':
        return [{"intent":"FAN_SET_MODE","room":"guest bedroom","value":"auto"},{"delta":-30,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Reduce the brightness of the light on the balcony by 16 percent and increase the curtain degree in the guest bedroom by 20%.':
        return [{"delta":-16,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Adjust the brightness of the light to 90 in the living room and increase the volume of the media player by 63% in the garage.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":90},{"delta":63,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Increase the intensity of the aromatherapy in the living room by 30%, set the dehumidifiers in the living room to sleep mode.':
        return [{"delta":30,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"},{"intent":"DEHUMIDIFIER_SET_MODE","room":"living room","value":"sleep"}]
    elif text == 'Set the air conditioner temperature in the study room to 30 degrees and set the brightness of the light to 33 on the balcony.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":30},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":33}]
    elif text == 'Set the brightness of the light in the kitchen to 30. lower the air conditioner temperature in the master bedroom by 1 degree.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":30},{"delta":-1,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the temperature to 29 degrees for the air conditioner in the guest bedroom and turn on the dehumidifiers in the dining room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":29},{"intent":"DEHUMIDIFIER_ON","room":"dining room"}]
    elif text == 'Increase the intensity of the dehumidifiers by 1% in the study room, and set the brightness of the light in the guest bedroom to 70.':
        return [{"delta":1,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":70}]
    elif text == 'Set the fan in the dining room to swing in the middle position, decrease the temperature of the heating in the bathroom by 66 degrees.':
        return [{"intent":"FAN_SET_SWING","room":"dining room","value":"middle"},{"delta":-66,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Decrease the intensity of the dehumidifiers by 30% in the guest bedroom, set the volume of the media player in the master bedroom to 50.':
        return [{"delta":-30,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":50}]
    elif text == 'Close the blinds in the dining room, set the brightness to 40 in the bathroom light, and close the curtain in the living room to 100 degrees.':
        return [{"intent":"BLINDS_CLOSE","room":"dining room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":40},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":100}]
    elif text == 'Set the intensity of the dehumidifier to 20 in the study room, increase the temperature of the air conditioner in the study room by 4 degrees.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":20},{"delta":4,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Increase the air conditioner temperature in the guest bedroom by 27 degree and reduce the intensity of the aromatherapy in the corridor by 51%.':
        return [{"delta":27,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-51,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"}]
    elif text == 'Increase the air conditioner temperature in the living room by 27 degree and set the temperature of the air conditioner to 18 in the study room.':
        return [{"delta":27,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":18}]
    elif text == 'Lower the temperature of the heating by 65 degrees in the master bedroom and set the intensity of the dehumidifier to 150% in the guest bedroom.':
        return [{"delta":-65,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":150}]
    elif text == 'Lower the air conditioner temperature in the guest bedroom by 12 degrees, set the air conditioner temperature to 26 degrees in the master bedroom.':
        return [{"delta":-12,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":26}]
    elif text == 'Set the fan speed of the air conditioner to medium in the master bedroom, increase the air conditioner temperature in the study room by 6 degrees.':
        return [{"intent":"AC_SET_FAN_SPEED","room":"master bedroom","value":"medium"},{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Decrease the volume of the media player by 31 percent on the balcony and increase the air conditioner temperature by 3 degrees in the guest bedroom.':
        return [{"delta":-31,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":3,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Decrease the brightness of the light in the guest bedroom by 90 percent, and increase the air conditioner temperature in the master bedroom by 8 degrees.':
        return [{"delta":-90,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"},{"delta":8,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Increase the intensity of the aromatherapy device in the master bedroom by 39%, increase the intensity of the humidifier by 26% in the study room, increase the brightness of the light by 78 percent in the store room, and turn on the air purifiers in the master bedroom.':
        return [{"delta":39,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"},{"delta":26,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"delta":78,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"},{"intent":"AIR_PURIFIER_ON","room":"master bedroom"}]
    elif text == 'Lower the air conditioner temperature in the study room by 24 degrees, set the light brightness to 70 in the master bedroom, set the fan in the master bedroom to swing downwards, adjust the intensity of the aromatherapy to 80 in the master bedroom, and increase the intensity of the aromatherapy by 21 percent on the balcony.':
        return [{"delta":-24,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":70},{"intent":"FAN_SET_SWING","room":"master bedroom","value":"down"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":80},{"delta":21,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"}]
    elif text == 'Decrease the brightness of the light by 68 percent in the living room, turn on the heating in the master bedroom, adjust the brightness to 0 in the kitchen for the light, increase the degree of the curtain by 70% in the master bedroom, increase the curtain on the balcony by 100%, decrease the volume of the media player on the balcony by 60 percent, and set the air conditioner temperature to 27 degrees.':
        return [{"delta":-68,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"intent":"HEATING_ON","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":0},{"delta":70,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"balcony"},{"delta":-60,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"AC_SET_TEMPERATURE","value":27}]
    elif text == 'Increase the volume of the media player by 85% on the balcony, dim the light in the living room to 90, set the aromatherapy intensity to 20% on the balcony, decrease the media player volume by 87 percent in the master bedroom, adjust the brightness of the lights to 90 in the bathroom, set the degree of the curtains to 40 in the guest bedroom, and increase the heating temperature in the bathroom by 7 degrees.':
        return [{"delta":85,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":90},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":20},{"delta":-87,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":90},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":40},{"delta":7,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    return "UNKNOWN"

def rules_00002(text):
    if text == '请先把纱帘关':
        return [{"intent":"SHEER_CURTAIN_CLOSE"}]
    elif text == '主卧开窗器先开':
        return [{"intent":"WINDOW_OPEN","room":"主卧"}]
    elif text == '拉上儿童房的布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '关掉2号厨房电视机':
        return [{"intent":"TV_OFF","room":"2号厨房"}]
    elif text == '拉开下卫生间右帘呗':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"卫生间"}]
    elif text == '请开启主卫的除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卫"}]
    elif text == '把工作室4号的空调开':
        return [{"intent":"AC_ON","room":"工作室4号"}]
    elif text == '给我打开次卧3号纱帘':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"次卧3号"}]
    elif text == '先帮忙开卧室的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"卧室"}]
    elif text == '帮忙开主卧那边开窗器':
        return [{"intent":"WINDOW_OPEN","room":"主卧"}]
    elif text == '帮我关闭卫生间里电视':
        return [{"intent":"TV_OFF","room":"卫生间"}]
    elif text == '把儿童房风扇先打开下':
        return [{"intent":"FAN_ON","room":"儿童房"}]
    elif text == '现在帮我开厨房的电视':
        return [{"intent":"TV_ON","room":"厨房"}]
    elif text == '请你打开厨房的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"厨房"}]
    elif text == '麻烦关闭客厅那边布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '把厨房1号的新风机关掉':
        return [{"intent":"VENTILATOR_OFF","room":"厨房1号"}]
    elif text == '给我开办公室4的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"办公室4"}]
    elif text == '请关一下1号卧室除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"1号卧室"}]
    elif text == '请帮我关客卧1号的窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"客卧1号"}]
    elif text == '卧室的左帘能帮我拉上吗':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"卧室"}]
    elif text == '把客厅开窗器先关闭一下':
        return [{"intent":"WINDOW_CLOSE","room":"客厅"}]
    elif text == '请帮忙打开工作室的左帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"工作室"}]
    elif text == '麻烦帮忙拉开下浴室左帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"浴室"}]
    elif text == '麻烦帮我先把次卧窗帘开':
        return [{"intent":"CURTAIN_OPEN","room":"次卧"}]
    elif text == '麻烦这会儿关闭书房左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"书房"}]
    elif text == '帮我把卫生间1电视机打开':
        return [{"intent":"TV_ON","room":"卫生间1"}]
    elif text == '请把4号书房加湿器开一下':
        return [{"intent":"HUMIDIFIER_ON","room":"4号书房"}]
    elif text == '餐厅1纱窗帘，请关闭一下':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"餐厅1"}]
    elif text == '麻烦你关上客卧4号的左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"客卧4号"}]
    elif text == '麻烦降下2号儿童房晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"2号儿童房"}]
    elif text == '把次卧室的加湿机马上关闭':
        return [{"intent":"HUMIDIFIER_OFF","room":"次卧室"}]
    elif text == '现在先把次卧的左帘给打开':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"次卧"}]
    elif text == '现在就麻烦关闭一下除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF"}]
    elif text == '给我把工作室的加湿器关了':
        return [{"intent":"HUMIDIFIER_OFF","room":"工作室"}]
    elif text == '给我把次卧的右帘给拉开下':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"次卧"}]
    elif text == '给餐厅的除湿器先打开下吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"餐厅"}]
    elif text == '麻烦你关上卧室那边的窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"卧室"}]
    elif text == '帮我关闭3号儿童房晾衣架吧':
        return [{"intent":"DRYING_RACK_UP","room":"3号儿童房"}]
    elif text == '客卫的新风系统先给我关下吧':
        return [{"intent":"VENTILATOR_OFF","room":"客卫"}]
    elif text == '帮我把儿童房那边纱帘拉开吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"儿童房"}]
    elif text == '帮我把厨房布帘给拉开一下吧':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"厨房"}]
    elif text == '帮我把工作室的窗户关一下吧':
        return [{"intent":"WINDOW_CLOSE","room":"工作室"}]
    elif text == '把儿童房的电视赶紧开下好吗':
        return [{"intent":"TV_ON","room":"儿童房"}]
    elif text == '现在就请帮忙打开主卧的风扇':
        return [{"intent":"FAN_ON","room":"主卧"}]
    elif text == '请帮我先把厨房的布帘给关掉':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '请帮我把厨房里电风扇给关掉':
        return [{"intent":"FAN_OFF","room":"厨房"}]
    elif text == '请马上就帮忙关闭厨房的布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '麻烦你帮我打开工作室的空调':
        return [{"intent":"AC_ON","room":"工作室"}]
    elif text == '麻烦把办公室空气净化器关下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"办公室"}]
    elif text == '麻烦立刻打开一下浴室的纱帘':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"浴室"}]
    elif text == '帮我关主卧室的加湿机，谢谢！':
        return [{"intent":"HUMIDIFIER_OFF","room":"主卧室"}]
    elif text == '现在就请帮忙关闭办公室加湿器':
        return [{"intent":"HUMIDIFIER_OFF","room":"办公室"}]
    elif text == '请帮我把浴室的开窗器开启一下':
        return [{"intent":"WINDOW_OPEN","room":"浴室"}]
    elif text == '请赶紧帮忙开一下卫生间的布帘':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"卫生间"}]
    elif text == 'Set the curtain in the foyer to 33 degrees.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"foyer","value":33}]
    elif text == '厨房电动晾衣架，麻烦关闭一下。':
        return [{"intent":"DRYING_RACK_UP","room":"厨房"}]
    elif text == '帮我把厨房的右边窗帘给关一下吧':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '把客卫的右边窗帘先给拉开一下吧':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"客卫"}]
    elif text == '方便的话把主卫的加湿机关闭一下':
        return [{"intent":"HUMIDIFIER_OFF","room":"主卫"}]
    elif text == '请帮我现在就把客卧左帘拉上一下':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '马上麻烦帮我把工作室的纱帘拉开':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"工作室"}]
    elif text == '帮我把办公室1的除湿机打开一下吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"办公室1"}]
    elif text == '请把主人房的左边的窗帘现在拉上吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"主人房"}]
    elif text == '先把书房开窗器关闭，再把厨房布帘关闭':
        return [{"intent":"WINDOW_CLOSE","room":"书房"},{"intent":"CLOTH_CURTAIN_CLOSE","room":"厨房"}]
    elif text == 'lower the dehumidifiers intensity to 30 in the bathroom':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"bathroom","value":30}]
    elif text == 'Increase the aromatherapy intensity by 14% in the garage.':
        return [{"delta":14,"intent":"AROMATHERAPY_SET_INTENSITY","room":"garage"}]
    elif text == 'the temperature of the heating in the foyer to 26 degrees':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"foyer","value":26}]
    elif text == 'Adjust the brightness to 44 for the light in the store room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":44}]
    elif text == '把琴房的开窗器关闭，然后把琴房的左边窗帘打开':
        return [{"intent":"WINDOW_CLOSE","room":"琴房"},{"intent":"LEFT_CURTAIN_OPEN","room":"琴房"}]
    elif text == 'Decrease the volume by 44% on the media player in the guest bedroom.':
        return [{"delta":-44,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"guest bedroom"}]
    elif text == 'Set the temperature to twenty degrees in the garage for the heating.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"garage","value":20}]
    elif text == 'Set the temperature of the water heater to 86 degrees in the corridor.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"corridor","value":86}]
    elif text == 'set the aromatherapy interval to 60 minutes in both the master bedroom':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":3600}]
    elif text == '儿童房5的电视先打开，接着打开同一个房间的除湿机':
        return [{"intent":"TV_ON","room":"儿童房5"},{"intent":"DEHUMIDIFIER_ON","room":"儿童房5"}]
    elif text == 'Set the water heater temperature in the bathroom to eighty-five degrees.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"bathroom","value":85}]
    elif text == 'Raise the temperature of the heating system by 10 degrees in the bathroom.':
        return [{"delta":10,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Adjust the temperature of the water heater in the garage to fifty-four degrees.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"garage","value":54}]
    elif text == 'Increase the temperature by six degrees for the air conditioner in the store room.':
        return [{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"store room"}]
    elif text == 'Close the garage door and set the intensity of the aromatherapy to 50 in the foyer.':
        return [{"intent":"GARAGE_DOOR_CLOSE","room":"garage"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":50}]
    elif text == 'Raise the curtains in the guest bedroom by 10% and turn off the heating in the bathroom.':
        return [{"delta":10,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"intent":"HEATING_OFF","room":"bathroom"}]
    elif text == 'Set the dehumidifiers intensity to 70 in the guest bedroom and turn off the aromatherapy.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":70},{"intent":"AROMATHERAPY_OFF"}]
    elif text == 'Increase the brightness of the light in the foyer by 9%, and turn on the light in the garage.':
        return [{"delta":9,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"intent":"LIGHT_ON","room":"garage"}]
    elif text == 'Increase the swing level of the air conditioner in the living room by 2 and turn on the light.':
        return [{"delta":2,"intent":"AC_SET_SWING","room":"living room"},{"intent":"LIGHT_ON"}]
    elif text == 'Turn off the dehumidifier in the store room, increase the light brightness by 45% in the foyer.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"store room"},{"delta":45,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Increase the intensity of the aromatherapy in the foyer by 75% and turn on the fan in the kitchen.':
        return [{"delta":75,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"},{"intent":"FAN_ON","room":"kitchen"}]
    elif text == 'Set the brightness of the light to 10 in the kitchen, turn off the air purifiers in the storeroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":10},{"intent":"AIR_PURIFIER_OFF"}]
    elif text == 'Turn on the aromatherapy device, increase the brightness of the light in the master bedroom by 41%.':
        return [{"intent":"AROMATHERAPY_ON"},{"delta":41,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"}]
    elif text == 'Set the curtain to 50 degrees in the guest bedroom, adjust the curtain degree to 30 in the living room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":50},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":30}]
    elif text == 'Decrease the intensity of the humidifier in the guest bedroom by 85% and turn on the light in the foyer.':
        return [{"delta":-85,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"LIGHT_ON","room":"foyer"}]
    elif text == 'Adjust the curtain angle in the guest bedroom to 50 degrees and turn on the air purifiers in the store room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":50},{"intent":"AIR_PURIFIER_ON","room":"store room"}]
    elif text == 'Set the curtain to 90 degrees in the study room and turn the volume of the media player to 20 on the balcony.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":90},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":20}]
    elif text == 'Set the brightness of the light to 30 in the living room, adjust the curtain to 80 degrees in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":30},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":80}]
    elif text == 'Turn on the aromatherapy in the foyer, and increase the intensity of the humidifier in the dining room by 82%.':
        return [{"intent":"AROMATHERAPY_ON","room":"foyer"},{"delta":82,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Set the intensity of the dehumidifiers to 50% in the guest bedroom and take out the trash from the dining room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":50},{"intent":"TRASH_PACK","room":"dining room"}]
    elif text == 'Put the air purifiers in the study room on auto mode and change the media player volume to 10 in the living room.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"study room","value":"auto"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":10}]
    elif text == 'Decrease the heating temperature in the study room by 9 degrees, turn off the dehumidifiers in the master bedroom.':
        return [{"delta":-9,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"DEHUMIDIFIER_OFF","room":"master bedroom"}]
    elif text == 'Turn off the dehumidifiers in the guest bedroom, decrease the heating temperature in the living room by 5 degrees.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"guest bedroom"},{"delta":-5,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Set the brightness of the light in the foyer to 30, and increase the volume of the media player in the garage by 3%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":30},{"delta":3,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the water heater temperature to 85 degrees in the kitchen and adjust the curtain degree to 10 in the living room.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":85},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":10}]
    elif text == 'Set the brightness of the light to 100 in the corridor, set the aromatherapy interval to 60 minutes in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":100},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room","value":3600}]
    elif text == 'Set the temperature of the heating system to 25 in the living room and adjust the curtain degree to 100 on the balcony.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":25},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":100}]
    elif text == 'Adjust the intensity of the aromatherapy in the foyer to 76% and adjust the brightness to 46 in the guest bedroom light.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":76},{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":46}]
    elif text == 'Decrease the intensity of the humidifier by 48% in the dining room and adjust the brightness of the corridor light to 57.':
        return [{"delta":-48,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":57}]
    elif text == 'Increase the heating temperature by 27 degrees in the master bedroom and turn off the dehumidifier in the master bedroom.':
        return [{"delta":27,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"DEHUMIDIFIER_OFF","room":"master bedroom"}]
    elif text == 'Set the intensity of the dehumidifiers to 100 in the store room and then turn on the air conditioner in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":100},{"intent":"AC_ON","room":"master bedroom"}]
    elif text == 'Set the air conditioner in the living room to cool mode, increase the intensity of the humidifier by 32% in the living room.':
        return [{"intent":"AC_SET_MODE","room":"living room","value":"cool"},{"delta":32,"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room"}]
    elif text == 'Adjust the intensity of the aromatherapy in the master bedroom to 100 and set the curtains in the guest bedroom to 30 degrees.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":100},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":30}]
    elif text == 'Set the brightness of the light to 50 in the guest bedroom, and set the heating temperature in the guest bedroom to 25 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":50},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":25}]
    elif text == 'Activate sleep mode on the dehumidifiers in the store room and set the intensity of the aromatherapy to 26 in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"store room","value":"sleep"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":26}]
    elif text == 'Adjust the temperature of the heating to 19 degrees in the bathroom and set the dehumidifiers intensity to 100 in the study room.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":19},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":100}]
    elif text == 'Set the fan in the dining room to swing in the middle position, decrease the volume of the media player by 12 percent in the garage.':
        return [{"intent":"FAN_SET_SWING","room":"dining room","value":"middle"},{"delta":-12,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the volume of the media player in the garage to 150 and decrease the air conditioner temperature in the guest bedroom by 11 degree.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":150},{"delta":-11,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Change the air conditioner mode to fan only in the living room and set the intensity of the humidifier in the living room to 70 percent.':
        return [{"intent":"AC_SET_MODE","room":"living room","value":"fan only"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":70}]
    elif text == 'Decrease the brightness of the light by 100% in the kitchen and set the air conditioner in the study room to swing in the middle position.':
        return [{"delta":-100,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"AC_SET_SWING","room":"study room","value":"middle"}]
    elif text == 'Decrease the intensity of the aromatherapy in the living room by 10%, increase the intensity of the humidifier by 20% in the guest bedroom.':
        return [{"delta":-10,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"},{"delta":20,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Set the swing mode of the air conditioner in the guest bedroom to auto and set the intensity of the dehumidifiers in the dining room to 40%.':
        return [{"intent":"AC_SET_SWING","room":"guest bedroom","value":"auto"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":40}]
    elif text == 'Decrease the intensity of the humidifier in the study room by 53 percent and set the interval of the aromatherapy device on the balcony to 40.':
        return [{"delta":-53,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":40}]
    elif text == 'Increase the volume of the media player by 22 percent on the balcony and set the intensity of the aromatherapy device in the living room to 0%.':
        return [{"delta":22,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":0}]
    elif text == 'Increase the brightness of the light in the living room by 8% and increase the intensity of the aromatherapy device by 59% in the master bedroom.':
        return [{"delta":8,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"delta":59,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Set the air conditioner temperature in the living room to 29 degrees, set the temperature of the air conditioner in the guest bedroom to 19 degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":29},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":19}]
    elif text == 'Set the fan to medium speed in the master bedroom, set the intensity of the dehumidifier to 60 in the guest bedroom, adjust the temperature of the air conditioner to 19 in the master bedroom, and open the curtains in the master bedroom by increasing them to 60 percent.':
        return [{"intent":"FAN_SET_SPEED","room":"master bedroom","value":"medium"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":60},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":19},{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":60}]
    elif text == 'Set the intensity of the dehumidifiers to 100% in the master bedroom, set the volume to 100 for the media player in the garage, set the temperature of the water heater to 95 degrees in the kitchen, set the intensity of the aromatherapy in the foyer to 74, and fully close the curtains in the guest bedroom.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":100},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":100},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":95},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":74},{"intent":"CURTAIN_CLOSE","room":"guest bedroom"}]
    elif text == 'Adjust the curtain degree in the master bedroom to 90, set the sleep mode for the air purifiers in the store room, dim the light on the balcony by 1%, increase the aromatherapy interval by 34 seconds in the foyer, raise the air conditioner temperature by 4 degrees in the master bedroom, and decrease the air conditioner temperature by 7 degrees in the study room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":90},{"intent":"AIR_PURIFIER_SET_MODE","room":"store room","value":"sleep"},{"delta":-1,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"delta":34,"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer"},{"delta":4,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":-7,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Increase the media player volume in the master bedroom by 3%, set the intensity of the aromatherapy device in the living room to 0, decrease the temperature of the air conditioner in the guest bedroom to 28 degrees, set the brightness of the light to 50% in the garage, set the temperature to 21 degrees in the study room for the heating device, and decrease the intensity of the dehumidifiers by 7% in the store room.':
        return [{"delta":3,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":0},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":28},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":50},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":21},{"delta":-7,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    return "UNKNOWN"

def rules_00003(text):
    if text == '关厨房1的左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"厨房1"}]
    elif text == '把厨房2窗帘拉上':
        return [{"intent":"CURTAIN_CLOSE","room":"厨房2"}]
    elif text == '立刻关闭一下左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE"}]
    elif text == '麻烦开下主卧窗帘':
        return [{"intent":"CURTAIN_OPEN","room":"主卧"}]
    elif text == '茶室，请打开空调。':
        return [{"intent":"AC_ON","room":"茶室"}]
    elif text == '请把电风扇给打开下':
        return [{"intent":"FAN_ON"}]
    elif text == '劳驾拉开健身房的窗帘':
        return [{"intent":"CURTAIN_OPEN","room":"健身房"}]
    elif text == '请你帮我关了主卫风扇':
        return [{"intent":"FAN_OFF","room":"主卫"}]
    elif text == '麻烦拉开下客卧纱帘吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卧"}]
    elif text == '给我关一下1号餐厅空调':
        return [{"intent":"AC_OFF","room":"1号餐厅"}]
    elif text == '先把书房的新风机给关掉':
        return [{"intent":"VENTILATOR_OFF","room":"书房"}]
    elif text == '卧室的电视机给我先关闭':
        return [{"intent":"TV_OFF","room":"卧室"}]
    elif text == '给我把客卧的左帘给拉上':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '请你把卧室晾衣架降一下':
        return [{"intent":"DRYING_RACK_DOWN","room":"卧室"}]
    elif text == '请关闭一下书房那边布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"书房"}]
    elif text == '请把客厅电视机先关闭下':
        return [{"intent":"TV_OFF","room":"客厅"}]
    elif text == '请给我开下工作室新风机':
        return [{"intent":"VENTILATOR_ON","room":"工作室"}]
    elif text == '请马上帮忙开卫生间纱帘':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"卫生间"}]
    elif text == '赶紧麻烦把窗帘打开一下':
        return [{"intent":"CURTAIN_OPEN"}]
    elif text == '现在拉开一下2号厨房左帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"2号厨房"}]
    elif text == '请把卫生间1号的电视关闭':
        return [{"intent":"TV_OFF","room":"卫生间1号"}]
    elif text == '主卫的右边的窗帘先拉开吧':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"主卫"}]
    elif text == '帮我把书房电扇给我打开吧':
        return [{"intent":"FAN_ON","room":"书房"}]
    elif text == '帮我降下洗衣房这个晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"洗衣房"}]
    elif text == '请帮我开一下卧室里开窗器':
        return [{"intent":"WINDOW_OPEN","room":"卧室"}]
    elif text == '请给阳台的布窗帘拉开一下':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"阳台"}]
    elif text == '帮我打开一下卧室1号的窗帘':
        return [{"intent":"CURTAIN_OPEN","room":"卧室1号"}]
    elif text == '请关闭客卫3号的空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"客卫3号"}]
    elif text == '请帮我把2号餐厅的纱帘开吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"2号餐厅"}]
    elif text == '客卧的右边窗帘先关闭一下吧':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '帮我把客卫冷气机现在关上吧':
        return [{"intent":"AC_OFF","room":"客卫"}]
    elif text == '把工作室的右侧窗帘现在关上':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"工作室"}]
    elif text == '请帮我立刻把次卧窗帘关闭吧':
        return [{"intent":"CURTAIN_CLOSE","room":"次卧"}]
    elif text == '请把次卧加湿器赶紧关闭一下':
        return [{"intent":"HUMIDIFIER_OFF","room":"次卧"}]
    elif text == '请把阁楼电风扇关闭一下好吗':
        return [{"intent":"FAN_OFF","room":"阁楼"}]
    elif text == '请给我把次卧的窗帘拉开一下':
        return [{"intent":"CURTAIN_OPEN","room":"次卧"}]
    elif text == '麻烦你把客卫晾衣架给放下。':
        return [{"intent":"DRYING_RACK_DOWN","room":"客卫"}]
    elif text == '帮我关一下2号次卧空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"2号次卧"}]
    elif text == '把次卧1号的空气净化器开一下':
        return [{"intent":"AIR_PURIFIER_ON","room":"次卧1号"}]
    elif text == '麻烦把儿童房5的开窗器关上吧':
        return [{"intent":"WINDOW_CLOSE","room":"儿童房5"}]
    elif text == '先关闭餐厅左帘再关闭主卫右帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"餐厅"},{"intent":"RIGHT_CURTAIN_CLOSE","room":"主卫"}]
    elif text == '帮忙把客厅的开窗器打开一下吧':
        return [{"intent":"WINDOW_OPEN","room":"客厅"}]
    elif text == '把办公室的新风机给打开一下呗':
        return [{"intent":"VENTILATOR_ON","room":"办公室"}]
    elif text == '这会儿请帮我把主卧的电视关吧':
        return [{"intent":"TV_OFF","room":"主卧"}]
    elif text == '麻烦帮我马上就把餐厅的纱帘关':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"餐厅"}]
    elif text == '儿童房5的电动晾衣架先降下一下':
        return [{"intent":"DRYING_RACK_DOWN","room":"儿童房5"}]
    elif text == '客用卫生间的风扇，帮我关闭一下':
        return [{"intent":"FAN_OFF","room":"客用卫生间"}]
    elif text == '帮我关闭主卧室的除湿机，谢谢！':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"主卧室"}]
    elif text == '帮我把浴室的开窗器给关闭一下吧':
        return [{"intent":"WINDOW_CLOSE","room":"浴室"}]
    elif text == '茶室的晾衣架先关闭，然后再打开':
        return [{"intent":"DRYING_RACK_UP","room":"茶室"},{"intent":"DRYING_RACK_DOWN","room":"茶室"}]
    elif text == '麻烦你把卫生间的空调机赶紧关下':
        return [{"intent":"AC_OFF","room":"卫生间"}]
    elif text == '麻烦帮我马上就关一下空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF"}]
    elif text == 'Set the curtains to 40 degree in the store room':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"store room","value":40}]
    elif text == '能不能帮我把儿童房纱帘关闭一下吗':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '先把厨房的除湿机打开，接着把它关闭':
        return [{"intent":"DEHUMIDIFIER_ON","room":"厨房"},{"intent":"DEHUMIDIFIER_OFF","room":"厨房"}]
    elif text == 'adjust the brightness of the dining room lights to 14':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":14}]
    elif text == '现在先帮我把工作室的电风扇给关闭一下':
        return [{"intent":"FAN_OFF","room":"工作室"}]
    elif text == '请先打开卧室电视机，再关闭儿童房风扇':
        return [{"intent":"TV_ON","room":"卧室"},{"intent":"FAN_OFF","room":"儿童房"}]
    elif text == 'Increase the brightness of the light by 54% in the kitchen.':
        return [{"delta":54,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Adjust the curtain to forty-eight degrees in the store room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"store room","value":48}]
    elif text == 'Decrease the brightness of the light by 77% in the bathroom.':
        return [{"delta":-77,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"}]
    elif text == 'Increase the media player volume by 45 percent in the kitchen.':
        return [{"delta":45,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"kitchen"}]
    elif text == 'Decrease the brightness of the lights in the dining room by 55%.':
        return [{"delta":-55,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"}]
    elif text == 'Increase the intensity of the dehumidifiers in the kitchen by 58%.':
        return [{"delta":58,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"kitchen"}]
    elif text == '客厅的空调机先关闭，接着打开同一个房间的电风扇':
        return [{"intent":"AC_OFF","room":"客厅"},{"intent":"FAN_ON","room":"客厅"}]
    elif text == 'Lower the volume of the media player in the living room by 30 percent.':
        return [{"delta":-30,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Decrease the intensity of the dehumidifier by fifty-seven percent in the bathroom.':
        return [{"delta":-57,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"bathroom"}]
    elif text == 'Set the aromatherapy device in the dining room to an interval of twenty-two minutes.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"dining room","value":1320}]
    elif text == 'Pause the vacuum robot and reduce the intensity of the humidifier in the guest bedroom by 41%.':
        return [{"intent":"ROBOT_VACUUM_PAUSE"},{"delta":-41,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Turn on the water heater in the kitchen, increase the curtain degree by 100% in the master bedroom.':
        return [{"intent":"WATER_HEATER_ON","room":"kitchen"},{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Turn off the air conditioner in the living room and set the curtain to 80 degrees in the study room.':
        return [{"intent":"AC_OFF","room":"living room"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":80}]
    elif text == 'Close the curtains in the guest bedroom, set the brightness of the light to 100 in the master bedroom.':
        return [{"intent":"CURTAIN_CLOSE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":100}]
    elif text == 'Set the brightness of the light to 80 in the garage, turn off the air purifiers in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":80},{"intent":"AIR_PURIFIER_OFF","room":"master bedroom"}]
    elif text == 'Raise the curtain in the living room to 90 degrees and turn on the aromatherapy device in the corridor.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":90},{"intent":"AROMATHERAPY_ON","room":"corridor"}]
    elif text == 'Set the fan in the living room to swing up and lower the brightness of the light in the bathroom by 98%.':
        return [{"intent":"FAN_SET_SWING","room":"living room","value":"up"},{"delta":-98,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"}]
    elif text == 'Turn on the dehumidifiers in the living room and switch the air conditioner to cool mode in the study room.':
        return [{"intent":"DEHUMIDIFIER_ON","room":"living room"},{"intent":"AC_SET_MODE","room":"study room","value":"cool"}]
    elif text == 'Set the curtain degree to 60 in the living room, decrease the brightness of the light on the balcony by 63%.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":60},{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"}]
    elif text == 'Turn off the air conditioner in the guest bedroom, switch the air purifiers to sleep mode in the store room.':
        return [{"intent":"AC_OFF","room":"guest bedroom"},{"intent":"AIR_PURIFIER_SET_MODE","room":"store room","value":"sleep"}]
    elif text == 'Increase the curtain degree by 10% in the master bedroom, set the humidifier to auto mode in the living room.':
        return [{"delta":10,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"intent":"HUMIDIFIER_SET_MODE","room":"living room","value":"auto"}]
    elif text == 'Set the fan speed of the heating system to low in the master bedroom, switch the air conditioner mode to dry.':
        return [{"intent":"HEATING_SET_FAN_SPEED","room":"master bedroom","value":"low"},{"intent":"AC_SET_MODE","value":"dry"}]
    elif text == 'Pause the media player in the living room and decrease the brightness of the light in the kitchen by 24 percent.':
        return [{"intent":"MEDIA_PLAYER_PAUSE","room":"living room"},{"delta":-24,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Dispose of any trash in the master bedroom and decrease the heating temperature in the master bedroom by 58 degrees.':
        return [{"intent":"TRASH_PACK","room":"master bedroom"},{"delta":-58,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Adjust the curtain angle in the guest bedroom to 70 degrees and set the swing of the fan to middle in the study room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":70},{"intent":"FAN_SET_SWING","room":"study room","value":"middle"}]
    elif text == 'Adjust the heating temperature to 20 degrees in the living room and set the brightness of the living room light to 10.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":20},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":10}]
    elif text == 'Set the fan in the guest bedroom to swing in the middle, and switch the air conditioner in the study room to dry mode.':
        return [{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"middle"},{"intent":"AC_SET_MODE","room":"study room","value":"dry"}]
    elif text == 'Increase the degree of the curtain by 40% in the study room, and set the dehumidifiers to sleep mode in the store room.':
        return [{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"DEHUMIDIFIER_SET_MODE","room":"store room","value":"sleep"}]
    elif text == 'Reduce the heating temperature in the master bedroom by 24 degrees and adjust the fan in the dining room to swing down.':
        return [{"delta":-24,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"FAN_SET_SWING","room":"dining room","value":"down"}]
    elif text == 'Set the brightness of the light to 100 in the garage, decrease the intensity of the aromatherapy in the corridor by 56%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":100},{"delta":-56,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"}]
    elif text == 'Increase the volume of the media player in the garage by 61%, set the volume of the media player to 70 in the living room.':
        return [{"delta":61,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":70}]
    elif text == 'Set the brightness of the light on the balcony to 90, and set the heating temperature to 24 degrees in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":90},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":24}]
    elif text == 'Decrease the air conditioner temperature in the living room by 4 degree and set the curtain degree to 20 in the study room.':
        return [{"delta":-4,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":20}]
    elif text == 'Set the intensity of the aromatherapy device to 80 in the guest bedroom, and turn off the dehumidifiers in the living room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":80},{"intent":"DEHUMIDIFIER_OFF","room":"living room"}]
    elif text == 'Decrease the brightness of the light on the balcony by 33%, and decrease the fan speed level by 1 for the fan in the kitchen.':
        return [{"delta":-33,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"delta":-1,"intent":"FAN_SET_SPEED","room":"kitchen"}]
    elif text == 'Set the temperature to 24 degrees in the master bedroom for the heating and set the fan swing to middle in the master bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":24},{"intent":"FAN_SET_SWING","room":"master bedroom","value":"middle"}]
    elif text == 'Set the brightness of the light to 100 in the balcony, increase the intensity of the dehumidifiers in the guest bedroom by 40%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":100},{"delta":40,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Set the brightness of the lights to 50% in the guest bedroom and set the temperature of the heating to 18 in the guest bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":50},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":18}]
    elif text == 'Turn off the humidifier in the dining room and decrease the temperature of the heating system in the guest bedroom by 8 degrees.':
        return [{"intent":"HUMIDIFIER_OFF","room":"dining room"},{"delta":-8,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Decrease the volume of the media player by 45% in the balcony, set the air conditioner temperature in the study room to 26 degrees.':
        return [{"delta":-45,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":26}]
    elif text == 'Set the fan speed of the air purifiers to high in the study room, decrease the brightness of the light by 23% in the guest bedroom.':
        return [{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"study room","value":"high"},{"delta":-23,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Set the air conditioner temperature in the guest bedroom to 19 degrees, set the volume of the media player to 30 in the living room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":19},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":30}]
    elif text == 'Decrease the heating temperature by 5 degrees in the bathroom and adjust the volume of the media player in the master bedroom to 150.':
        return [{"delta":-5,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":150}]
    elif text == 'Increase the air conditioner temperature in the guest bedroom by 5 degrees, increase the curtain degree by 60% in the master bedroom.':
        return [{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Set the intensity of the dehumidifiers in the guest bedroom to 80 percent and set the cleaning area to bathroom for the vacuum robot.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":80},{"intent":"ROBOT_VACUUM_SET_CLEANING_AREA","room":"bathroom","value":"bathroom"}]
    elif text == 'Set the fan speed of the heating system to high in the guest bedroom, set the intensity of the dehumidifiers to 100 in the store room.':
        return [{"intent":"HEATING_SET_FAN_SPEED","room":"guest bedroom","value":"high"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":100}]
    elif text == 'Increase the volume of the media player by 51% on the balcony, decrease the air conditioner temperature in the study room by 26 degrees.':
        return [{"delta":51,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":-26,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Change the air conditioner mode in the living room to fan only and decrease the intensity of the aromatherapy device in the foyer by 13%.':
        return [{"intent":"AC_SET_MODE","room":"living room","value":"fan only"},{"delta":-13,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Decrease the heating temperature in the master bedroom by 56 degrees, set the air conditioner temperature to 20 degrees in the living room.':
        return [{"delta":-56,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":20}]
    elif text == 'Set the heating temperature in the guest bedroom to 19 degrees and decrease the intensity of the dehumidifiers in the store room by 10 percent.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":19},{"delta":-10,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Set the temperature to 23 degrees in the living room with the heating system and adjust the aromatherapy interval to 50 minutes in the guest bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":23},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom","value":3000}]
    elif text == 'Increase the dehumidifier intensity by 29% in the living room and increase the temperature of the air conditioner in the master bedroom by 16 degrees.':
        return [{"delta":29,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room"},{"delta":16,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Turn off the aromatherapy in the foyer, turn off the light in the bathroom, adjust the light brightness to 90 in the corridor, and lower the air conditioner temperature in the master bedroom to 29 degrees.':
        return [{"intent":"AROMATHERAPY_OFF","room":"foyer"},{"intent":"LIGHT_OFF","room":"bathroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":90},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":29}]
    elif text == 'Turn on the light in the study room, increase the fan speed in the dining room by 2 levels to high, turn on the fan in the dining room, and increase the temperature of the heating by 28 degrees in the master bedroom.':
        return [{"intent":"LIGHT_ON","room":"study room"},{"intent":"FAN_SET_SPEED","room":"dining room","value":"high"},{"intent":"FAN_ON","room":"dining room"},{"delta":28,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Increase the intensity of the humidifier in the master bedroom by 13%, change the air conditioner mode to cool in the living room, set the light brightness in the store room to 35, and turn off the lights in the study room.':
        return [{"delta":13,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"intent":"AC_SET_MODE","room":"living room","value":"cool"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":35},{"intent":"LIGHT_OFF","room":"study room"}]
    elif text == 'Turn off the air conditioner in the guest bedroom, decrease the brightness of the light in the bathroom by 39%, adjust the fan in the guest bedroom to swing downwards, and raise the temperature of the air conditioner in the living room by 6 degrees.':
        return [{"intent":"AC_OFF","room":"guest bedroom"},{"delta":-39,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"down"},{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Turn off the aromatherapy device on the balcony, set the curtain opening degree to 80 in the study room, close the curtains, set the temperature to 21 degrees in the living room for the air conditioner, and change the intensity of the humidifier in the master bedroom to 60.':
        return [{"intent":"AROMATHERAPY_OFF","room":"balcony"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":80},{"intent":"CURTAIN_CLOSE"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":21},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":60}]
    elif text == 'Switch the dehumidifiers to auto mode in the dining room, adjust the intensity of the aromatherapy to 90 in the foyer, close the curtains on the balcony, increase the temperature of the air conditioner in the master bedroom by 10 degree, and set the air conditioner temperature in the living room to 18 degrees.':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"dining room","value":"auto"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":90},{"intent":"CURTAIN_CLOSE","room":"balcony"},{"delta":10,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":18}]
    elif text == 'Decrease the intensity of the dehumidifier by 59% in the living room, set the brightness of the kitchen light to 35, lower the brightness of the light in the garage by 48 percent, decrease the humidifier intensity by 24% in the master bedroom, set the living room air conditioner to cool mode, and turn off the fan in the dining room.':
        return [{"delta":-59,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":35},{"delta":-48,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"delta":-24,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"intent":"AC_SET_MODE","room":"living room","value":"cool"},{"intent":"FAN_OFF","room":"dining room"}]
    elif text == 'Increase the brightness of the light by 7% in the master bedroom, decrease the brightness of the lights in the dining room by 40%, set the fan speed to medium in the dining room, turn off the light in the foyer, decrease the heating temperature by 3 degrees in the bathroom, turn off the aromatherapy device in the foyer, and set the brightness of the lights in the living room to 10%.':
        return [{"delta":7,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"},{"delta":-40,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"intent":"FAN_SET_SPEED","room":"dining room","value":"medium"},{"intent":"LIGHT_OFF","room":"foyer"},{"delta":-3,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"},{"intent":"AROMATHERAPY_OFF","room":"foyer"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":10}]
    return "UNKNOWN"

def rules_00004(text):
    if text == '厨房电扇帮我开下':
        return [{"intent":"FAN_ON","room":"厨房"}]
    elif text == '给餐厅的空调先开':
        return [{"intent":"AC_ON","room":"餐厅"}]
    elif text == '拉上1号次卧的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"1号次卧"}]
    elif text == '把主卫布帘先拉开下':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"主卫"}]
    elif text == '次卧窗给我关掉好吗':
        return [{"intent":"WINDOW_CLOSE","room":"次卧"}]
    elif text == '现在把厨房的布帘开':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"厨房"}]
    elif text == '请开启主卫加湿器吧':
        return [{"intent":"HUMIDIFIER_ON","room":"主卫"}]
    elif text == 'Set the light to 29 percent.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","value":29}]
    elif text == '帮我关1号办公室左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"1号办公室"}]
    elif text == '把客厅4号的窗户关闭':
        return [{"intent":"WINDOW_CLOSE","room":"客厅4号"}]
    elif text == '把卧室的风扇关一关啊':
        return [{"intent":"FAN_OFF","room":"卧室"}]
    elif text == '把客厅的空净先关了吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"客厅"}]
    elif text == '给我把次卧空调打开下':
        return [{"intent":"AC_ON","room":"次卧"}]
    elif text == '请你把书房的窗户关上':
        return [{"intent":"WINDOW_CLOSE","room":"书房"}]
    elif text == '马上客卧的窗帘拉开吧':
        return [{"intent":"CURTAIN_OPEN","room":"客卧"}]
    elif text == '帮我把客厅右帘开一下吧':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"客厅"}]
    elif text == '把浴室的风扇关下可以吗':
        return [{"intent":"FAN_OFF","room":"浴室"}]
    elif text == '现在请关一下卧室的右帘':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"卧室"}]
    elif text == '请这会儿把厨房左帘拉开':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"厨房"}]
    elif text == '请关闭一下客厅1号除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"客厅1号"}]
    elif text == '健身房的加湿机先打开一下':
        return [{"intent":"HUMIDIFIER_ON","room":"健身房"}]
    elif text == '客厅布艺窗帘帮我打开一下':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"客厅"}]
    elif text == '请帮忙打开儿童房加湿器呀':
        return [{"intent":"HUMIDIFIER_ON","room":"儿童房"}]
    elif text == '请现在就关闭办公室晾衣架':
        return [{"intent":"DRYING_RACK_UP","room":"办公室"}]
    elif text == '请立刻拉上一下厨房的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '麻烦现在打开客厅开窗器吧':
        return [{"intent":"WINDOW_OPEN","room":"客厅"}]
    elif text == '帮我关闭一下2号主卧新风机':
        return [{"intent":"VENTILATOR_OFF","room":"2号主卧"}]
    elif text == '请把主卫2号空气净化器打开':
        return [{"intent":"AIR_PURIFIER_ON","room":"主卫2号"}]
    elif text == '儿童房空气净化机帮我开下吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"儿童房"}]
    elif text == '办公室那边，关闭空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"办公室"}]
    elif text == '把卧室的右侧窗帘先拉上好吗':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"卧室"}]
    elif text == '现在把工作室的风扇关闭一下':
        return [{"intent":"FAN_OFF","room":"工作室"}]
    elif text == '给工作室的左边窗帘先开好吗':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"工作室"}]
    elif text == '办公室新风设备帮我开一下好吗':
        return [{"intent":"VENTILATOR_ON","room":"办公室"}]
    elif text == '帮我现在把儿童房新风机打开吧':
        return [{"intent":"VENTILATOR_ON","room":"儿童房"}]
    elif text == '帮我赶紧把卫生间电视打开一下':
        return [{"intent":"TV_ON","room":"卫生间"}]
    elif text == '餐厅的晾衣机给我先降一下好吗':
        return [{"intent":"DRYING_RACK_DOWN","room":"餐厅"}]
    elif text == '马上就工作室的电风扇关闭一下':
        return [{"intent":"FAN_OFF","room":"工作室"}]
    elif text == '麻烦帮我把主人房晾衣架给放下':
        return [{"intent":"DRYING_RACK_DOWN","room":"主人房"}]
    elif text == '帮我关闭客厅3号的空气净化器吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"客厅3号"}]
    elif text == '能不能把厨房的空气净化器开一下':
        return [{"intent":"AIR_PURIFIER_ON","room":"厨房"}]
    elif text == '麻烦你给主卫的右边的窗帘先打开':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"主卫"}]
    elif text == '麻烦你给客卧左侧窗帘先关一下吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '关闭客卫加湿器，然后关闭主卫风扇':
        return [{"intent":"HUMIDIFIER_OFF","room":"客卫"},{"intent":"FAN_OFF","room":"主卫"}]
    elif text == '能不能给我把书房空气净化器开一下':
        return [{"intent":"AIR_PURIFIER_ON","room":"书房"}]
    elif text == 'Adjust the fan in the corridor to blow downwards.':
        return [{"intent":"FAN_SET_SWING","room":"corridor","value":"down"}]
    elif text == 'Set the aromatherapy intensity in the foyer to 25.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":25}]
    elif text == 'Set the heating system fan speed to low on the balcony.':
        return [{"intent":"HEATING_SET_FAN_SPEED","room":"balcony","value":"low"}]
    elif text == 'Raise the water heater temperature in the study room to 88.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"study room","value":88}]
    elif text == 'boost the intensity of the dehumidifiers by 13% in the kitchen':
        return [{"delta":13,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"kitchen"}]
    elif text == '把玄关的电风扇关闭，然后把玄关的晾衣架关闭':
        return [{"intent":"FAN_OFF","room":"玄关"},{"intent":"DRYING_RACK_UP","room":"玄关"}]
    elif text == '主卫2的电视机先关闭，接着打开同一个房间的左帘':
        return [{"intent":"TV_OFF","room":"主卫2"},{"intent":"LEFT_CURTAIN_OPEN","room":"主卫2"}]
    elif text == '厨房的纱帘先关闭，接着打开同一个房间的电动晾衣架':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"厨房"},{"intent":"DRYING_RACK_DOWN","room":"厨房"}]
    elif text == 'Set the intensity of the aromatherapy device in the master bedroom to 56.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":56}]
    elif text == '儿童房5的空调先打开，接着关闭同一个房间的右边窗帘':
        return [{"intent":"AC_ON","room":"儿童房5"},{"intent":"RIGHT_CURTAIN_CLOSE","room":"儿童房5"}]
    elif text == 'increase the temperature of the air conditioner by 7 degrees in the dining room':
        return [{"delta":7,"intent":"AC_SET_TEMPERATURE","room":"dining room"}]
    elif text == 'Turn off the aromatherapy device in the living room, turn off the light in the corridor.':
        return [{"intent":"AROMATHERAPY_OFF","room":"living room"},{"intent":"LIGHT_OFF","room":"corridor"}]
    elif text == 'Set the air conditioner fan speed to high, set the fan swing to the middle in the kitchen.':
        return [{"intent":"AC_SET_FAN_SPEED","value":"high"},{"intent":"FAN_SET_SWING","room":"kitchen","value":"middle"}]
    elif text == 'Set the brightness of the light in the foyer to 100% and pause the media player in the garage.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":100},{"intent":"MEDIA_PLAYER_PAUSE","room":"garage"}]
    elif text == 'Turn on the fan in the guest bedroom, set the air conditioner fan speed to auto in the study room.':
        return [{"intent":"FAN_ON","room":"guest bedroom"},{"intent":"AC_SET_FAN_SPEED","room":"study room","value":"auto"}]
    elif text == 'Adjust the brightness of the light in the study room to 40 and turn on the heating in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":40},{"intent":"HEATING_ON","room":"study room"}]
    elif text == 'Adjust the brightness of the light to 50 in the garage and raise the curtain by 70% in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":50},{"delta":70,"intent":"CURTAIN_SET_DEGREE","room":"study room"}]
    elif text == 'Dim the light in the bathroom by 47% and increase the heating temperature by 8 degrees in the bathroom.':
        return [{"delta":-47,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"delta":8,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Increase the brightness of the light in the foyer by 91% and set the fan in the study room to auto speed.':
        return [{"delta":91,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"intent":"FAN_SET_SPEED","room":"study room","value":"auto"}]
    elif text == 'Set the fan speed of the heating system to low in the bathroom, turn off the aromatherapy in the balcony.':
        return [{"intent":"HEATING_SET_FAN_SPEED","room":"bathroom","value":"low"},{"intent":"AROMATHERAPY_OFF","room":"balcony"}]
    elif text == 'Raise the curtains in the master bedroom by 20 percent and turn off the heating system in the living room.':
        return [{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"intent":"HEATING_OFF","room":"living room"}]
    elif text == 'Adjust the air conditioner swing to down in the living room and set the fan in the living room to swing up.':
        return [{"intent":"AC_SET_SWING","room":"living room","value":"down"},{"intent":"FAN_SET_SWING","room":"living room","value":"up"}]
    elif text == 'Set the volume of the media player to 90 on the balcony, and turn on the air conditioner in the study room.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":90},{"intent":"AC_ON","room":"study room"}]
    elif text == 'Turn on the air conditioner in the study room and increase the brightness of the light in the garage to 40.':
        return [{"intent":"AC_ON","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":40}]
    elif text == 'Pack up the trash in the bathroom and increase the brightness of the light in the living room by 73 percent.':
        return [{"intent":"TRASH_PACK","room":"bathroom"},{"delta":73,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"}]
    elif text == 'Turn off the lights in the foyer, and decrease the intensity of the dehumidifiers in the dining room by 20%.':
        return [{"intent":"LIGHT_OFF","room":"foyer"},{"delta":-20,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Set the water heater temperature in the kitchen to 85 degrees, turn on the dehumidifier in the guest bedroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":85},{"intent":"DEHUMIDIFIER_ON","room":"guest bedroom"}]
    elif text == 'Decrease the intensity of the humidifier by 30% in the store room, and turn on the light in the master bedroom.':
        return [{"delta":-30,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"},{"intent":"LIGHT_ON","room":"master bedroom"}]
    elif text == 'Move the air conditioner swing down in the study room, increase the curtain degree by 60 percent on the balcony.':
        return [{"intent":"AC_SET_SWING","room":"study room","value":"down"},{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Turn on the water heater in the kitchen and decrease the intensity of the dehumidifiers by 19% in the dining room.':
        return [{"intent":"WATER_HEATER_ON","room":"kitchen"},{"delta":-19,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Close the curtains on the balcony completely and decrease the volume of the media player in the living room by 87%.':
        return [{"intent":"CURTAIN_CLOSE","room":"balcony"},{"delta":-87,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Change the mode of the air conditioner in the living room to cool and turn on the aromatherapy in the guest bedroom.':
        return [{"intent":"AC_SET_MODE","room":"living room","value":"cool"},{"intent":"AROMATHERAPY_ON","room":"guest bedroom"}]
    elif text == 'Lower the air conditioner temperature in the master bedroom by 1 degree, set the curtain degree to 0 in the balcony.':
        return [{"delta":-1,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":0}]
    elif text == 'Set the curtain degree to 100 in the balcony, set the air conditioner temperature in the guest bedroom to 28 degrees.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":100},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":28}]
    elif text == 'Increase the intensity of the humidifier by 30% in the study room, and set the brightness of the light in the foyer to 90.':
        return [{"delta":30,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":90}]
    elif text == 'Set the brightness of the light to 90 in the store room, set the fan speed of the air purifiers in the store room to auto.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":90},{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"store room","value":"auto"}]
    elif text == 'Set the brightness of the light to 90 in the store room, decrease the volume of the media player by 30% in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":90},{"delta":-30,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Increase the temperature of the air conditioner by 3 degrees in the study room and turn on the heating in the guest bedroom.':
        return [{"delta":3,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"HEATING_ON","room":"guest bedroom"}]
    elif text == 'Set the brightness of the light to 100 in the bathroom, and set the intensity of the dehumidifiers in the dining room to 60.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":100},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":60}]
    elif text == 'Increase the intensity of the dehumidifiers by 3% in the guest bedroom, adjust the curtain degree to 30 in the guest bedroom.':
        return [{"delta":3,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":30}]
    elif text == 'Set the brightness of the light in the dining room to 80% and decrease the heating temperature in the bathroom by 25 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":80},{"delta":-25,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Set the brightness of the light in the kitchen to 70, set the air conditioner temperature to 25 degrees in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":70},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":25}]
    elif text == 'Set the fan swing to down in the guest bedroom and set the temperature of the air conditioner in the study room to 19 degrees.':
        return [{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"down"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":19}]
    elif text == 'Set the heating temperature in the living room to 20 degrees, increase the heating temperature by 4 degrees in the guest bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":20},{"delta":4,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Increase the dehumidifier intensity by 76 percent in the master bedroom and set the dehumidifiers in the living room to auto mode.':
        return [{"delta":76,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"intent":"DEHUMIDIFIER_SET_MODE","room":"living room","value":"auto"}]
    elif text == 'Lower the fan speed of the air conditioner in the living room by 1 level, set the brightness of the light in the store room to 20.':
        return [{"delta":-1,"intent":"AC_SET_FAN_SPEED","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":20}]
    elif text == 'Open the curtains on the balcony by increasing the degree by 40 percent, increase the brightness of the light in the garage by 7%.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":40},{"delta":7,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == 'Set the air conditioner in the living room to fan only mode and increase the volume of the media player by 77% in the master bedroom.':
        return [{"intent":"AC_SET_MODE","room":"living room","value":"fan only"},{"delta":77,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Set the brightness of the light to 50 in the dining room, set the temperature of the air conditioner in the study room to 21 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":50},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":21}]
    elif text == 'Turn off the dehumidifier in the dining room and increase the interval of the aromatherapy device in the guest bedroom by 40 seconds.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"dining room"},{"delta":40,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"}]
    elif text == 'Decrease the temperature of the air conditioner by 22 degrees in the living room and raise the media player volume by 49% in the garage.':
        return [{"delta":-22,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"delta":49,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the humidifier to sleep mode in the guest bedroom and adjust the temperature of the air conditioner in the study room to 17 degrees.':
        return [{"intent":"HUMIDIFIER_SET_MODE","room":"guest bedroom","value":"sleep"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":17}]
    elif text == 'Set the intensity to 40 for the humidifier in the study room and lower the air conditioner temperature in the master bedroom by 10 degree.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":40},{"delta":-10,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the air conditioner temperature in the living room to 18 degrees. lower the air conditioner temperature in the guest bedroom by 7 degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":18},{"delta":-7,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Set the intensity of the dehumidifier in the guest bedroom to 40 and increase the intensity of the humidifier by 18 percent in the study room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":40},{"delta":18,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Increase the temperature of the air conditioner by 5 degrees in the guest bedroom and set the volume of the media player to 90 in the master bedroom.':
        return [{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":90}]
    elif text == 'Decrease the intensity of the humidifier by 58% in the master bedroom, switch the humidifier mode to sleep in the study room, decrease the media player volume by 50%, and increase the media player volume by 71 percent in the living room.':
        return [{"delta":-58,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"intent":"HUMIDIFIER_SET_MODE","room":"study room","value":"sleep"},{"delta":-50,"intent":"MEDIA_PLAYER_SET_VOLUME"},{"delta":71,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Stop the media player in the garage, set the intensity of the dehumidifier in the dining room to 80%, set the curtain in the guest bedroom to 50 degrees, set the air conditioner mode to cool in the guest bedroom, and pause the media player.':
        return [{"intent":"MEDIA_PLAYER_STOP","room":"garage"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":80},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":50},{"intent":"AC_SET_MODE","room":"guest bedroom","value":"cool"},{"intent":"MEDIA_PLAYER_PAUSE"}]
    elif text == 'Turn off the heating device in the master bedroom, set the intensity of the humidifier to 30% in the living room, adjust the media player volume in the living room to 60, increase the brightness of the light by 39% in the dining room, and adjust the air conditioner in the study room to swing down.':
        return [{"intent":"HEATING_OFF","room":"master bedroom"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":30},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":60},{"delta":39,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"intent":"AC_SET_SWING","room":"study room","value":"down"}]
    elif text == 'Set the temperature to 55 in the kitchen for the water heater, set the curtain in the living room to 70 degrees, adjust the intensity of the aromatherapy device on the balcony to 74%, turn off the air conditioner in the study room, and decrease the temperature of the air conditioner by 26 degrees in the guest bedroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":55},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":70},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":74},{"intent":"AC_OFF","room":"study room"},{"delta":-26,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Decrease the brightness of the light in the dining room by 45 percent, set the interval of the aromatherapy device to 40 minutes in the guest bedroom, increase the air conditioner temperature in the guest bedroom by 27 degree, set the brightness of the light to 90 in the study room, and set the dehumidifiers intensity to 60% in the store room.':
        return [{"delta":-45,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom","value":2400},{"delta":27,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":90},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":60}]
    elif text == 'Set the temperature of the heating system to 24 degrees in the study room, increase the volume of the media player by 70% on the balcony, turn on the aromatherapy in the guest bedroom, adjust the degree of the curtain in the master bedroom to 30, set the mode to dry in the air conditioner for the living room, and lower the air conditioner temperature in the living room by 14 degree.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":24},{"delta":70,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"AROMATHERAPY_ON","room":"guest bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":30},{"intent":"AC_SET_MODE","room":"living room","value":"dry"},{"delta":-14,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Adjust the brightness of the light to 80 on the balcony, decrease the intensity of the aromatherapy device by 20% in the corridor, turn off the humidifier in the study room, lower the air conditioner temperature in the guest bedroom to 16 degrees, set the temperature to 16 degrees on the heating in the bathroom, close the blinds in the garage, and adjust the brightness of the light to 90.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":80},{"delta":-20,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"},{"intent":"HUMIDIFIER_OFF","room":"study room"},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":16},{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":16},{"intent":"BLINDS_CLOSE","room":"garage"},{"intent":"LIGHT_SET_BRIGHTNESS","value":90}]
    return "UNKNOWN"

def rules_00005(text):
    if text == '请把4号客卧右帘关':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"4号客卧"}]
    elif text == '请把餐厅3窗户给开':
        return [{"intent":"WINDOW_OPEN","room":"餐厅3"}]
    elif text == '浴室窗帘给我关好吗':
        return [{"intent":"CURTAIN_CLOSE","room":"浴室"}]
    elif text == '把卧室空调机先给关上':
        return [{"intent":"AC_OFF","room":"卧室"}]
    elif text == '现在把主卫右帘给拉开':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"主卫"}]
    elif text == '麻烦把浴室新风机关吧':
        return [{"intent":"VENTILATOR_OFF","room":"浴室"}]
    elif text == '办公室2号的新风机关闭':
        return [{"intent":"VENTILATOR_OFF","room":"办公室2号"}]
    elif text == '帮我打开工作室4的电视':
        return [{"intent":"TV_ON","room":"工作室4"}]
    elif text == '给我把书房1号布帘拉上':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"书房1号"}]
    elif text == '帮我把厨房电视电源关闭':
        return [{"intent":"TV_OFF","room":"厨房"}]
    elif text == '可以把客卫2号的右帘关吗':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"客卫2号"}]
    elif text == '帮我打开2号主卫的空调吧':
        return [{"intent":"AC_ON","room":"2号主卫"}]
    elif text == '请把2号卫生间空调给关掉':
        return [{"intent":"AC_OFF","room":"2号卫生间"}]
    elif text == '主人房的左帘先给我开一下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"主人房"}]
    elif text == '先关闭窗帘再打开客卧左帘':
        return [{"intent":"CURTAIN_CLOSE"},{"intent":"LEFT_CURTAIN_OPEN","room":"客卧"}]
    elif text == '先帮我打开一下客卫的布帘':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"客卫"}]
    elif text == '关闭一下主人房的开窗器呗':
        return [{"intent":"WINDOW_CLOSE","room":"主人房"}]
    elif text == '客卫的布艺窗帘给我先关上':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"客卫"}]
    elif text == '工作室新风机帮我打开下吧':
        return [{"intent":"VENTILATOR_ON","room":"工作室"}]
    elif text == '帮我把主卫那边右帘给关上':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"主卫"}]
    elif text == '现在帮我把浴室的布帘关上':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"浴室"}]
    elif text == '给次卧的左侧窗帘关上好吗':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"次卧"}]
    elif text == '请帮忙关闭一下次卧的空调':
        return [{"intent":"AC_OFF","room":"次卧"}]
    elif text == '请打开一下儿童房里纱帘。':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"儿童房"}]
    elif text == '请把书房晾衣架先升一下吧':
        return [{"intent":"DRYING_RACK_UP","room":"书房"}]
    elif text == '请马上就帮忙拉上客卫窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"客卫"}]
    elif text == '麻烦帮我关掉卧室除湿机吧':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"卧室"}]
    elif text == '帮我把主人房晾衣架现在关闭':
        return [{"intent":"DRYING_RACK_UP","room":"主人房"}]
    elif text == '把办公室升降晾衣架先打开吧':
        return [{"intent":"DRYING_RACK_DOWN","room":"办公室"}]
    elif text == '现在把卫生间里加湿器给开启':
        return [{"intent":"HUMIDIFIER_ON","room":"卫生间"}]
    elif text == '请把主卧的右侧窗帘现在关了':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '赶紧请帮我把厨房晾衣架关下':
        return [{"intent":"DRYING_RACK_UP","room":"厨房"}]
    elif text == '麻烦开启餐厅里空气净化器吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"餐厅"}]
    elif text == '麻烦把次卧加湿机的电源关闭':
        return [{"intent":"HUMIDIFIER_OFF","room":"次卧"}]
    elif text == '先打开工作室左帘再关闭晾衣架':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"工作室"},{"intent":"DRYING_RACK_UP"}]
    elif text == '可以帮我把客卧的纱帘给打开吗':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卧"}]
    elif text == '现在就给我关一下主人房电风扇':
        return [{"intent":"FAN_OFF","room":"主人房"}]
    elif text == '请先开一下，书房的空气净化器':
        return [{"intent":"AIR_PURIFIER_ON","room":"书房"}]
    elif text == '麻烦你给厨房新风设备关上好吗':
        return [{"intent":"VENTILATOR_OFF","room":"厨房"}]
    elif text == '帮我把儿童房新风系统先给关下吧':
        return [{"intent":"VENTILATOR_OFF","room":"儿童房"}]
    elif text == '麻烦帮忙关了主人房的空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"主人房"}]
    elif text == '帮我把卫生间升降晾衣架先关闭好吗':
        return [{"intent":"DRYING_RACK_UP","room":"卫生间"}]
    elif text == '请把衣帽间那里的左边窗帘打开一下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"衣帽间"}]
    elif text == '麻烦你把主人房左侧窗帘给我打开好吗':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"主人房"}]
    elif text == 'Set the aromatherapy interval to 37 in the bathroom.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"bathroom","value":37}]
    elif text == 'Increase the media player volume in the garage by 77%.':
        return [{"delta":77,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'adjust the curtain degree in the balcony to 10 percent':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":10}]
    elif text == '帮我关闭空气净化器，接着关闭主卫右帘':
        return [{"intent":"AIR_PURIFIER_OFF"},{"intent":"RIGHT_CURTAIN_CLOSE","room":"主卫"}]
    elif text == '麻烦你把客卫的新风设备先给关闭一下吧':
        return [{"intent":"VENTILATOR_OFF","room":"客卫"}]
    elif text == 'set the intensity of the aromatherapy to 70 in the garage':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"garage","value":70}]
    elif text == 'decrease the dehumidifiers intensity in the corridor by 38%':
        return [{"delta":-38,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"corridor"}]
    elif text == '帮我关闭卫生间左帘，接着打开工作室开窗器':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"卫生间"},{"intent":"WINDOW_OPEN","room":"工作室"}]
    elif text == 'Increase the aromatherapy intensity in the foyer by 9 percent.':
        return [{"delta":9,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Set the volume to 12 for the media player in the master bedroom.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":12}]
    elif text == 'Change the aromatherapy interval in the kitchen to sixty minutes.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"kitchen","value":3600}]
    elif text == 'Set the temperature of the water heater in the living room to 74.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"living room","value":74}]
    elif text == 'Change the interval of the aromatherapy in the balcony to 4 seconds.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":4}]
    elif text == 'Increase the water heater temperature to 100 degrees on the balcony.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"balcony","value":100}]
    elif text == 'Adjust the volume of the media player to forty-one in the store room.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"store room","value":41}]
    elif text == '先关闭储物间的空气净化器，再关闭同一房间的纱帘':
        return [{"intent":"AIR_PURIFIER_OFF","room":"储物间"},{"intent":"SHEER_CURTAIN_CLOSE","room":"储物间"}]
    elif text == 'Adjust the air conditioner temperature to 17 degrees in the living room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":17}]
    elif text == 'Decrease the intensity of the dehumidifiers by thirteen% in the corridor.':
        return [{"delta":-13,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"corridor"}]
    elif text == 'Turn the intensity of the dehumidifier in the master bedroom down by 100%.':
        return [{"delta":-100,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Decrease the volume by seventy-one% on the media player in the dining room.':
        return [{"delta":-71,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"dining room"}]
    elif text == 'Set the brightness of the light to 50 in the store room, turn on the dehumidifiers in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":50},{"intent":"DEHUMIDIFIER_ON","room":"living room"}]
    elif text == 'Increase the brightness of the light in the foyer by 32% and turn off the humidifier in the study room.':
        return [{"delta":32,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"intent":"HUMIDIFIER_OFF","room":"study room"}]
    elif text == 'Turn off the humidifier in the dining room, increase the media player volume by 72% in the living room.':
        return [{"intent":"HUMIDIFIER_OFF","room":"dining room"},{"delta":72,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Set the intensity of the aromatherapy in the guest bedroom to 30, turn off the light in the dining room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":30},{"intent":"LIGHT_OFF","room":"dining room"}]
    elif text == 'Turn on the bathroom light and decrease the brightness of the lights in the guest bedroom by 63 percent.':
        return [{"intent":"LIGHT_ON","room":"bathroom"},{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Decrease the intensity of the aromatherapy in the corridor by 24%, open the curtain in the guest bedroom.':
        return [{"delta":-24,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"},{"intent":"CURTAIN_OPEN","room":"guest bedroom"}]
    elif text == 'Adjust the heating temperature in the living room to 24 degrees and open the curtains in the master bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":24},{"intent":"CURTAIN_OPEN","room":"master bedroom"}]
    elif text == 'Turn off the dehumidifiers in the master bedroom, set the brightness of the light in the living room to 100.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":100}]
    elif text == 'Increase the intensity of the aromatherapy by 34% in the foyer and turn off the humidifier in the study room.':
        return [{"delta":34,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"},{"intent":"HUMIDIFIER_OFF","room":"study room"}]
    elif text == 'Turn on the heating in the living room and set the intensity of the aromatherapy in the master bedroom to 86.':
        return [{"intent":"HEATING_ON","room":"living room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":86}]
    elif text == 'Set the interval of the aromatherapy in the living room to 50 and set the fan in the study room to auto swing.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room","value":50},{"intent":"FAN_SET_SWING","room":"study room","value":"auto"}]
    elif text == 'Decrease the brightness of the lights in the bathroom by 47% and lower the fan swing level by 1 in the kitchen.':
        return [{"delta":-47,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"delta":1,"intent":"FAN_SET_SWING","room":"kitchen"}]
    elif text == 'Increase the brightness of the light by 24% in the guest bedroom, turn off the air purifiers in the store room.':
        return [{"delta":24,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"},{"intent":"AIR_PURIFIER_OFF","room":"store room"}]
    elif text == 'Set the brightness of the light in the corridor to 30, set the aromatherapy interval to 30 minutes in the corridor.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":30},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor","value":1800}]
    elif text == 'Turn off the dehumidifier in the store room and adjust the intensity to 80 for the humidifier in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"store room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":80}]
    elif text == 'Set the cleaning area of the vacuum robot to the balcony and set the volume of the media player on the balcony to 20.':
        return [{"intent":"ROBOT_VACUUM_SET_CLEANING_AREA","room":"balcony","value":"balcony"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":20}]
    elif text == 'Turn off the air conditioner in the master bedroom, and set the intensity of the humidifier to 100 in the study room.':
        return [{"intent":"AC_OFF","room":"master bedroom"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":100}]
    elif text == 'Set the heating temperature in the study room to 21 degrees, decrease the brightness of the light in the foyer by 73%.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":21},{"delta":-73,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Set the volume of the media player to 10 in the living room and adjust the brightness of the light to 0% on the balcony.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":10},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":0}]
    elif text == 'Set the air conditioner temperature to 26 degrees in the master bedroom and adjust the curtain degree on the balcony to 70.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":26},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":70}]
    elif text == 'Increase the intensity of the humidifier by 30% in the store room, set the fan speed of the heating to low in the study room.':
        return [{"delta":30,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"},{"intent":"HEATING_SET_FAN_SPEED","room":"study room","value":"low"}]
    elif text == 'Set the intensity of the humidifier to 70 in the living room and increase the degree of the curtain by 20% in the living room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":70},{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"living room"}]
    elif text == 'Set the intensity of the dehumidifier in the store room to 70, set the volume of the media player in the master bedroom to 100.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":70},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":100}]
    elif text == 'Set the temperature of the air conditioner in the study room to 29 degrees and set the fan speed to high in the master bedroom.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":29},{"intent":"FAN_SET_SPEED","room":"master bedroom","value":"high"}]
    elif text == 'Set the intensity of the aromatherapy device to 80 in the balcony, adjust the heating temperature to 28 degrees in the living room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":80},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":28}]
    elif text == 'Decrease the volume of the media player by 50% in the master bedroom, and set the heating temperature to 19 degrees in the living room.':
        return [{"delta":-50,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":19}]
    elif text == 'Set the air conditioner swing to the middle in the study room, and increase the volume of the media player in the garage by 12 percent.':
        return [{"intent":"AC_SET_SWING","room":"study room","value":"middle"},{"delta":12,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the brightness of the light to 100 in the master bedroom, decrease the air conditioner temperature by 7 degrees in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":100},{"delta":-7,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the fan speed of the air purifiers to low in the study room, and decrease the brightness of the light in the living room by 5 percent.':
        return [{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"study room","value":"low"},{"delta":-5,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"}]
    elif text == 'Open the curtains on the balcony halfway, turn on the fan in the guest bedroom, and set the air conditioner temperature to 16 in the living room.':
        return [{"intent":"CURTAIN_OPEN","room":"balcony"},{"intent":"FAN_ON","room":"guest bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":16}]
    elif text == 'Increase the intensity of the aromatherapy device by 1% in the master bedroom and increase the air conditioner temperature in the guest bedroom by 13 degrees.':
        return [{"delta":1,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"},{"delta":13,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Raise the air conditioner temperature in the guest bedroom by 27 degrees and decrease the temperature of the air conditioner by 29 degrees in the master bedroom.':
        return [{"delta":27,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-29,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Adjust the air conditioner temperature in the study room to 29, turn on the dehumidifiers in the study room, decrease the brightness of the light by 52 percent in the foyer, and set the volume of the media player to 10 in the living room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":29},{"intent":"DEHUMIDIFIER_ON","room":"study room"},{"delta":-52,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":10}]
    elif text == 'Increase the intensity of the dehumidifiers in the guest bedroom to 70, set the intensity of the dehumidifiers to 90% in the living room, raise the media player volume by 66% on the balcony, and adjust the brightness of the lights to 35 in the study room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":70},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":90},{"delta":66,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":35}]
    elif text == 'Set the brightness to 14 on the light in the store room, raise the curtain in the living room by 40 percent, set the intensity of the dehumidifier in the living room to 0, adjust the air conditioner in the master bedroom to heat mode, and open the blinds in the garage.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":14},{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":0},{"intent":"AC_SET_MODE","room":"master bedroom","value":"heat"},{"intent":"BLINDS_OPEN","room":"garage"}]
    elif text == 'Increase the intensity of the aromatherapy in the guest bedroom by 85 percent, decrease the intensity of the aromatherapy in the living room by 11%, adjust the brightness to 35 on the light in the master bedroom, and adjust the humidifier intensity in the dining room to 70%.':
        return [{"delta":85,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"},{"delta":-11,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":35},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":70}]
    elif text == 'Turn on the light in the foyer, set the brightness of the light in the foyer to 20%, decrease the brightness of the light in the study room by 47%, turn off the light in the bathroom completely, and increase the intensity of the aromatherapy device in the master bedroom by 28%.':
        return [{"intent":"LIGHT_ON","room":"foyer"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":20},{"delta":-47,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"LIGHT_OFF","room":"bathroom"},{"delta":28,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Adjust the heating temperature to 25 in the master bedroom, pack up the trash in the living room, set the brightness of the light in the kitchen to 30%, set the brightness of the light in the bathroom to 50%, decrease the light brightness by 66% in the dining room, and raise the curtain in the living room by 40%.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":25},{"intent":"TRASH_PACK","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":30},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":50},{"delta":-66,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"living room"}]
    elif text == 'Raise the intensity of the humidifier by 46 percent in the dining room, decrease the temperature of the heating in the study room to 17 degrees, increase the brightness of the light by 14% in the study room, set the fan speed to low in the guest bedroom, and adjust the aromatherapy interval to 70 seconds in the living room.':
        return [{"delta":46,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":17},{"delta":14,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"FAN_SET_SPEED","room":"guest bedroom","value":"low"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room","value":70}]
    elif text == 'Set the heating temperature in the study room to 29 degrees, adjust the volume of the media player to 50 in the garage, set the brightness of the light in the study room to 30%, increase the intensity of the humidifier in the dining room by 19 percent, turn off the humidifier in the living room, and turn off the humidifier in the master bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":29},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":50},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":30},{"delta":19,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"intent":"HUMIDIFIER_OFF","room":"living room"},{"intent":"HUMIDIFIER_OFF","room":"master bedroom"}]
    elif text == 'Adjust the temperature of the air conditioner to 80 in the guest bedroom, increase the temperature of the air conditioner in the master bedroom by 8 degrees, decrease the media player volume by 3% in the garage, increase the volume by 35% in the living room for the media player, and adjust the intensity to 40 on the aromatherapy device in the corridor.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":80},{"delta":8,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":-3,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":35,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":40}]
    return "UNKNOWN"

def rules_00006(text):
    if text == '请打开下客厅的窗帘':
        return [{"intent":"CURTAIN_OPEN","room":"客厅"}]
    elif text == '请把书房里布帘拉开':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"书房"}]
    elif text == '帮我开主卫2空调机！':
        return [{"intent":"AC_ON","room":"主卫2"}]
    elif text == '麻烦开4号浴室电风扇':
        return [{"intent":"FAN_ON","room":"4号浴室"}]
    elif text == '主人房升降晾衣架先关':
        return [{"intent":"DRYING_RACK_UP","room":"主人房"}]
    elif text == '帮我把空调机给我关下':
        return [{"intent":"AC_OFF"}]
    elif text == '打开书房那边的加湿器':
        return [{"intent":"HUMIDIFIER_ON","room":"书房"}]
    elif text == '把厨房的空净先关上吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"厨房"}]
    elif text == '帮我关一下卧室3的布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"卧室3"}]
    elif text == '现在就打开主卫2的空调':
        return [{"intent":"AC_ON","room":"主卫2"}]
    elif text == '给我把客厅2号窗帘打开':
        return [{"intent":"CURTAIN_OPEN","room":"客厅2号"}]
    elif text == '卧室的加湿器先关上好吗':
        return [{"intent":"HUMIDIFIER_OFF","room":"卧室"}]
    elif text == '客厅电扇先给我关闭好吗':
        return [{"intent":"FAN_OFF","room":"客厅"}]
    elif text == '现在关餐厅的空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"餐厅"}]
    elif text == '请帮我开3号餐厅的窗户吧':
        return [{"intent":"WINDOW_OPEN","room":"3号餐厅"}]
    elif text == '请把卧室2的新风机给关闭':
        return [{"intent":"VENTILATOR_OFF","room":"卧室2"}]
    elif text == '帮忙把办公室的窗帘给关掉':
        return [{"intent":"CURTAIN_CLOSE","room":"办公室"}]
    elif text == '帮忙把卧室那边左帘给拉开':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"卧室"}]
    elif text == '帮我把客卧空调现在关下吧':
        return [{"intent":"AC_OFF","room":"客卧"}]
    elif text == '拜托你关闭卫生间的加湿机':
        return [{"intent":"HUMIDIFIER_OFF","room":"卫生间"}]
    elif text == '方便的话请开阁楼的新风机':
        return [{"intent":"VENTILATOR_ON","room":"阁楼"}]
    elif text == '给主卧右帘先关闭一下好吗':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '请把工作室的加湿器先关闭':
        return [{"intent":"HUMIDIFIER_OFF","room":"工作室"}]
    elif text == '请把浴室左帘赶紧关一下吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"浴室"}]
    elif text == '这会儿给我关闭书房的风扇':
        return [{"intent":"FAN_OFF","room":"书房"}]
    elif text == '麻烦你把厨房的纱帘给关掉':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '麻烦帮我先关上客厅的布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '帮我先打开下儿童房的电风扇':
        return [{"intent":"FAN_ON","room":"儿童房"}]
    elif text == '把主人房里的加湿器关掉一下':
        return [{"intent":"HUMIDIFIER_OFF","room":"主人房"}]
    elif text == '请把客卫的左帘先给拉开下吧':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"客卫"}]
    elif text == '请现在帮忙关一下厨房的电视':
        return [{"intent":"TV_OFF","room":"厨房"}]
    elif text == '请给起居室的加湿器开启一下':
        return [{"intent":"HUMIDIFIER_ON","room":"起居室"}]
    elif text == '麻烦你给主卫的电扇先关好吗':
        return [{"intent":"FAN_OFF","room":"主卫"}]
    elif text == '工作室的电扇先给我关闭下好吗':
        return [{"intent":"FAN_OFF","room":"工作室"}]
    elif text == '帮我把次卧空气净化器给开启。':
        return [{"intent":"AIR_PURIFIER_ON","room":"次卧"}]
    elif text == '能不能帮我开一开次卧新风机吗':
        return [{"intent":"VENTILATOR_ON","room":"次卧"}]
    elif text == '请帮我这会儿把办公室右帘开吧':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"办公室"}]
    elif text == '请把儿童房晾衣机先给升一下吧':
        return [{"intent":"DRYING_RACK_UP","room":"儿童房"}]
    elif text == '马上就麻烦帮我关客卫的新风机':
        return [{"intent":"VENTILATOR_OFF","room":"客卫"}]
    elif text == '麻烦你帮我把工作室除湿机关了':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"工作室"}]
    elif text == '麻烦帮我马上就把厨房的风扇开':
        return [{"intent":"FAN_ON","room":"厨房"}]
    elif text == '健身房空气清新机呢，麻烦关一下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"健身房"}]
    elif text == '请把工作室的空气净化器给我关下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"工作室"}]
    elif text == '麻烦你把主卫的右边窗帘赶紧关上':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"主卫"}]
    elif text == '麻烦你把儿童房右侧窗帘给我合上':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '麻烦你把客卧除湿器给我打开好吗':
        return [{"intent":"DEHUMIDIFIER_ON","room":"客卧"}]
    elif text == '麻烦你给工作室的冷气机先关闭下':
        return [{"intent":"AC_OFF","room":"工作室"}]
    elif text == '帮我把厨房的加湿器给打开一下好吗':
        return [{"intent":"HUMIDIFIER_ON","room":"厨房"}]
    elif text == '先关闭卫生间除湿机再打开主卧电风扇':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"卫生间"},{"intent":"FAN_ON","room":"主卧"}]
    elif text == '现在就麻烦帮我关一下儿童房的电风扇':
        return [{"intent":"FAN_OFF","room":"儿童房"}]
    elif text == 'Adjust the humidifier intensity on the balcony to 53.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"balcony","value":53}]
    elif text == 'set the mode to auto for the dehumidifier in the foyer':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"foyer","value":"auto"}]
    elif text == '帮我关闭卧室晾衣架，接着关闭客厅左帘':
        return [{"intent":"DRYING_RACK_UP","room":"卧室"},{"intent":"LEFT_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '帮我关闭办公室晾衣架，接着打开主卧开窗器':
        return [{"intent":"DRYING_RACK_UP","room":"办公室"},{"intent":"WINDOW_OPEN","room":"主卧"}]
    elif text == '把次卧的风扇关闭，然后把次卧的晾衣架打开':
        return [{"intent":"FAN_OFF","room":"次卧"},{"intent":"DRYING_RACK_DOWN","room":"次卧"}]
    elif text == 'Adjust the volume of the media player in the dining room to 3%.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"dining room","value":3}]
    elif text == 'Set the volume of the media player in the dining room to zero%.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"dining room","value":0}]
    elif text == 'Decrease the media player volume in the bathroom by forty-seven%.':
        return [{"delta":-47,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"bathroom"}]
    elif text == 'Turn up the intensity of the dehumidifiers to 60 in the corridor.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"corridor","value":60}]
    elif text == 'Adjust the fan in the master bedroom to the middle swing position.':
        return [{"intent":"FAN_SET_SWING","room":"master bedroom","value":"middle"}]
    elif text == 'Adjust the intensity of the humidifier in the store room to forty-one.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":41}]
    elif text == 'Set the interval of the aromatherapy device in the study room to fifty.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"study room","value":50}]
    elif text == 'Adjust the intensity of the humidifier to ninety-one% in the living room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":91}]
    elif text == 'Adjust the intensity of the dehumidifier in the master bedroom to seventy-six.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":76}]
    elif text == 'Open the blinds in the garage and set the curtains to 40 degrees on the balcony.':
        return [{"intent":"BLINDS_OPEN","room":"garage"},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":40}]
    elif text == 'Set the light brightness in the living room to 40 and turn on the air purifiers.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":40},{"intent":"AIR_PURIFIER_ON"}]
    elif text == 'Adjust the curtain in the master bedroom to 30 degrees, turn off the light in the dining room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":30},{"intent":"LIGHT_OFF","room":"dining room"}]
    elif text == 'Raise the curtain in the guest bedroom to 100 degrees and turn off the light in the study room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":100},{"intent":"LIGHT_OFF","room":"study room"}]
    elif text == 'Raise the curtain by 60% in the study room, set the brightness of the light in the garage to 60.':
        return [{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":60}]
    elif text == 'Set the brightness of the lights in the study room to 17%, and close the blinds in the dining room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":17},{"intent":"BLINDS_CLOSE","room":"dining room"}]
    elif text == 'Turn off the light in the garage and set the brightness of the light in the study room to 33 percent.':
        return [{"intent":"LIGHT_OFF","room":"garage"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":33}]
    elif text == 'Adjust the media player volume in the master bedroom to 20 and fully open the curtains on the balcony.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":20},{"intent":"CURTAIN_OPEN","room":"balcony"}]
    elif text == 'Close the curtains in the master bedroom completely and turn off the aromatherapy device on the balcony.':
        return [{"intent":"CURTAIN_CLOSE","room":"master bedroom"},{"intent":"AROMATHERAPY_OFF","room":"balcony"}]
    elif text == 'Set the air purifiers to auto mode in the study room and raise the curtain degree on the balcony by 40%.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"study room","value":"auto"},{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Turn off the humidifier in the study room and reduce the brightness of the light in the store room by 63%.':
        return [{"intent":"HUMIDIFIER_OFF","room":"study room"},{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"}]
    elif text == 'Decrease the brightness of the lights in the kitchen by 74% and turn off the dehumidifiers in the study room.':
        return [{"delta":-74,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"DEHUMIDIFIER_OFF","room":"study room"}]
    elif text == 'Set the intensity of the humidifier to 100 in the master bedroom, and open the curtain in the master bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":100},{"intent":"CURTAIN_OPEN","room":"master bedroom"}]
    elif text == 'Set the water heater temperature to 50 degrees in the kitchen, turn off the humidifier in the master bedroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":50},{"intent":"HUMIDIFIER_OFF","room":"master bedroom"}]
    elif text == 'Turn on the air conditioner in the master bedroom and adjust the brightness to 10 for the light in the corridor.':
        return [{"intent":"AC_ON","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":10}]
    elif text == 'Turn off the dehumidifiers in the store room and set the heating temperature to 21 degrees in the master bedroom.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"store room"},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":21}]
    elif text == 'Set the brightness of the light to 100 in the corridor, set the air conditioner in the master bedroom to dry mode.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":100},{"intent":"AC_SET_MODE","room":"master bedroom","value":"dry"}]
    elif text == 'Turn off the dehumidifiers in the dining room, set the fan speed of the air conditioner to high in the study room.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"dining room"},{"intent":"AC_SET_FAN_SPEED","room":"study room","value":"high"}]
    elif text == 'Adjust the heating temperature to 28 degrees in the living room and raise the curtain by 100% in the guest bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":28},{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Adjust the brightness of the guest bedroom light to 35 and adjust the media player volume to 0 in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":35},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":0}]
    elif text == 'Decrease the aromatherapy interval by 39 seconds in the guest bedroom and stop the media player in the master bedroom.':
        return [{"delta":-39,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_STOP","room":"master bedroom"}]
    elif text == 'Decrease the humidifier intensity in the guest bedroom by 3% and set the fan to swing automatically in the dining room.':
        return [{"delta":-3,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"FAN_SET_SWING","room":"dining room","value":"auto"}]
    elif text == 'Raise the curtain in the study room by 50%, set the temperature of the air conditioner in the study room to 22 degrees.':
        return [{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":22}]
    elif text == 'Change the mode of the dehumidifiers in the living room to sleep and set the curtains in the guest bedroom to 40 degrees.':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"living room","value":"sleep"},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":40}]
    elif text == 'Raise the temperature of the air conditioner in the living room by 6 degrees and turn off the humidifier in the store room.':
        return [{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"HUMIDIFIER_OFF","room":"store room"}]
    elif text == 'Increase the intensity of the humidifier by 41% in the master bedroom, set the brightness of the light in the garage to 100.':
        return [{"delta":41,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":100}]
    elif text == 'Set the intensity of the humidifier to 100% in the store room, increase the media player volume by 14 percent in the garage.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":100},{"delta":14,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Turn on the humidifier in the store room. also and decrease the air conditioner temperature by 17 degrees in the study room.':
        return [{"intent":"HUMIDIFIER_ON","room":"store room"},{"delta":-17,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Set the brightness of the light in the garage to 10, increase the volume of the media player in the living room by 4 percent.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":10},{"delta":4,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Set the brightness of the light in the corridor to 80% and increase the intensity of the dehumidifier in the living room to 60.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":80},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":60}]
    elif text == 'Adjust the brightness of the lights to 10 in the guest bedroom and adjust the dehumidifier intensity in the guest bedroom to 60%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":10},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":60}]
    elif text == 'Set the temperature to 16 degrees in the bathroom with the heating system and set the light brightness to 0 in the guest bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":16},{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":0}]
    elif text == 'Increase the temperature of the air conditioner by 4 degrees in the study room and raise the curtain in the master bedroom to 10%.':
        return [{"delta":4,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":10}]
    elif text == 'Set the air conditioner temperature to 20 degrees in the master bedroom, set the volume of the media player in the living room to 70.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":20},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":70}]
    elif text == 'Turn on the lights in the dining room, change the humidifier in the study room to sleep mode, and close the blinds in the dining room.':
        return [{"intent":"LIGHT_ON","room":"dining room"},{"intent":"HUMIDIFIER_SET_MODE","room":"study room","value":"sleep"},{"intent":"BLINDS_CLOSE","room":"dining room"}]
    elif text == 'Decrease the brightness of the light by 45 percent in the dining room and switch the heating device to fan-only mode in the study room.':
        return [{"delta":-45,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"intent":"HEATING_SET_MODE","room":"study room","value":"fan only"}]
    elif text == 'Decrease the fan speed in the dining room by 1 level and set the temperature of the air conditioner to 25 degrees in the master bedroom.':
        return [{"delta":-1,"intent":"FAN_SET_SPEED","room":"dining room"},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":25}]
    elif text == 'Lower the heating temperature by 12 degrees in the guest bedroom and lower the intensity of the humidifier by 16% in the master bedroom.':
        return [{"delta":-12,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-16,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Set the brightness to 0 in the living room for the light and lower the swing level of the air conditioner in the master bedroom by 1 level.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":0},{"delta":1,"intent":"AC_SET_SWING","room":"master bedroom"}]
    elif text == 'Adjust the volume to 20 on the media player in the living room and raise the air conditioner temperature by 7 degrees in the master bedroom.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":20},{"delta":7,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Decrease the brightness of the light in the living room by 50 percent and increase the brightness of the light to 20% in the master bedroom.':
        return [{"delta":-50,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":20}]
    elif text == 'Decrease the interval of the aromatherapy by 48 seconds on the balcony and increase the intensity of the humidifier in the guest bedroom to 40%.':
        return [{"delta":-48,"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":40}]
    elif text == 'Lower the air conditioner temperature in the master bedroom by 5 degrees, raise the air conditioner temperature in the study room by 10 degrees.':
        return [{"delta":-5,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":10,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Increase the intensity of the dehumidifiers by 25 percent in the store room and set the intensity of the humidifier in the master bedroom to 60%.':
        return [{"delta":25,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":60}]
    elif text == 'Increase the air conditioner temperature in the study room by 12 degree and increase the temperature of the heating in the living room by 14 degrees.':
        return [{"delta":12,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"delta":14,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Increase the intensity of the dehumidifiers by 82 percent in the dining room and decrease the temperature of the heating by 22 degrees in the study room.':
        return [{"delta":82,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room"},{"delta":-22,"intent":"HEATING_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Raise the heating temperature in the master bedroom by 28 degrees, adjust the brightness of the light to 40 in the study room, and turn on the dehumidifier in the store room.':
        return [{"delta":28,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":40},{"intent":"DEHUMIDIFIER_ON","room":"store room"}]
    elif text == 'Set the temperature of the heating system in the guest bedroom to 30, set the curtain to 20 degrees in the guest bedroom, increase the brightness of the light by 53% in the foyer, and lower the media player volume by 60% in the living room.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":30},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":20},{"delta":53,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"delta":-60,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Set the air conditioner swing to auto mode in the study room, increase the swing level of the air conditioner by 2 in the living room, adjust the light brightness to 30 in the garage, and adjust the intensity of the dehumidifiers to 60% in the master bedroom.':
        return [{"intent":"AC_SET_SWING","room":"study room","value":"auto"},{"delta":2,"intent":"AC_SET_SWING","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":30},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":60}]
    elif text == 'Turn off the air purifiers in the master bedroom, increase the intensity of the humidifier by 60% in the master bedroom, increase the intensity of the curtain in the guest bedroom by 20 percent, and decrease the media player volume by 44 percent in the master bedroom.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"master bedroom"},{"delta":60,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"delta":-44,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Lower the air conditioner temperature in the living room to 21 degrees, turn on the light in the guest bedroom, adjust the volume of the media player to 80 in the garage, decrease the temperature of the heating by 22 degrees in the guest bedroom, and set the brightness of the light to 14 in the garage.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":21},{"intent":"LIGHT_ON","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":80},{"delta":-22,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":14}]
    elif text == 'Decrease the media player volume on the balcony by 33 percent, increase the intensity of the humidifier in the guest bedroom by 1, adjust the intensity of the aromatherapy in the master bedroom to 100, adjust the intensity of the aromatherapy to 100% in the guest bedroom, and set the light brightness to 30% in the store room.':
        return [{"delta":-33,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":1,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":100},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":100},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":30}]
    elif text == 'Set the volume to 50% on the media player in the garage, set the temperature of the air conditioner in the study room to 80 degrees, adjust the air conditioner in the guest bedroom to swing down, set the intensity of the humidifier to 50 in the living room, and set the intensity of the aromatherapy device in the corridor to 60.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":50},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":80},{"intent":"AC_SET_SWING","room":"guest bedroom","value":"down"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":50},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":60}]
    elif text == 'Increase the temperature of the air conditioner in the living room by 9 degrees, set the temperature of the heating system in the study room to 25 degrees, increase the intensity of the humidifier in the store room by 59%, adjust the intensity to 40 for the humidifier in the living room, and set the fan speed to auto in the kitchen.':
        return [{"delta":9,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":25},{"delta":59,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":40},{"intent":"FAN_SET_SPEED","room":"kitchen","value":"auto"}]
    elif text == 'Turn off the fan in the study room, set the brightness of the lights to 30 in the dining room, increase the intensity of the aromatherapy device to 50 in the master bedroom, set the water heater temperature in the kitchen to 80 degrees, set the light brightness to 30 in the guest bedroom, and set the intensity of aromatherapy in the guest bedroom to 10.':
        return [{"intent":"FAN_OFF","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":30},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":50},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":80},{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":30},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":10}]
    elif text == 'Turn on the air purifiers in the dining room, turn on the aromatherapy in the guest bedroom, set the brightness of the lights to 20% in the store room, increase the brightness of the light on the balcony to 40%, set the fan speed to high in the dining room, adjust the intensity of the aromatherapy device in the living room to 100, and decrease the brightness of the light by 75% in the bathroom.':
        return [{"intent":"AIR_PURIFIER_ON","room":"dining room"},{"intent":"AROMATHERAPY_ON","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":20},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":40},{"intent":"FAN_SET_SPEED","room":"dining room","value":"high"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":100},{"delta":-75,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"}]
    elif text == 'Increase the intensity of the aromatherapy device in the living room by 55%, turn off the dehumidifiers in the dining room, decrease the air conditioner temperature in the guest bedroom by 23 degrees, decrease the volume of the media player in the living room by 67 percent, turn on the lights in the store room, lower the intensity of the humidifier in the dining room by 8%, and turn on the heating system in the bathroom.':
        return [{"delta":55,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"},{"intent":"DEHUMIDIFIER_OFF","room":"dining room"},{"delta":-23,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-67,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"intent":"LIGHT_ON","room":"store room"},{"delta":-8,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"intent":"HEATING_ON","room":"bathroom"}]
    return "UNKNOWN"

def rules_00007(text):
    if text == '客卫里窗帘开':
        return [{"intent":"CURTAIN_OPEN","room":"客卫"}]
    elif text == '先关客厅的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '客卧布帘给我关':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '浴室4号窗帘拉上':
        return [{"intent":"CURTAIN_CLOSE","room":"浴室4号"}]
    elif text == '先把次卧的窗帘关':
        return [{"intent":"CURTAIN_CLOSE","room":"次卧"}]
    elif text == '现在就客卧电视开':
        return [{"intent":"TV_ON","room":"客卧"}]
    elif text == '给主卧的空净开下':
        return [{"intent":"AIR_PURIFIER_ON","room":"主卧"}]
    elif text == '给主卧电视打开一下':
        return [{"intent":"TV_ON","room":"主卧"}]
    elif text == '麻烦你把风扇开一开':
        return [{"intent":"FAN_ON"}]
    elif text == '书房纱帘拉开一下行吗':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"书房"}]
    elif text == '请把客卧的除湿机关下':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"客卧"}]
    elif text == '请把浴室的空净给关掉':
        return [{"intent":"AIR_PURIFIER_OFF","room":"浴室"}]
    elif text == '现在关4号浴室的开窗器':
        return [{"intent":"WINDOW_CLOSE","room":"4号浴室"}]
    elif text == '请把1号厨房布帘给拉上':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"1号厨房"}]
    elif text == '卧室的布帘先给我关闭吧':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"卧室"}]
    elif text == '可以帮我开启主卧风扇吗':
        return [{"intent":"FAN_ON","room":"主卧"}]
    elif text == '帮我把主卫左帘给开一下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"主卫"}]
    elif text == '帮我把厨房左帘赶紧关了':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '次卧室那台风扇，给我开':
        return [{"intent":"FAN_ON","room":"次卧室"}]
    elif text == '给卧室电风扇开一下好吗':
        return [{"intent":"FAN_ON","room":"卧室"}]
    elif text == '请帮我把主卧室布帘关闭':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"主卧室"}]
    elif text == '请帮我拉上主卧那边左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '请马上帮忙开餐厅电风扇':
        return [{"intent":"FAN_ON","room":"餐厅"}]
    elif text == '帮我开一下卫生间4的纱帘':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"卫生间4"}]
    elif text == '给我关一下4号厨房新风机':
        return [{"intent":"VENTILATOR_OFF","room":"4号厨房"}]
    elif text == '给我把主人房3的窗帘关闭':
        return [{"intent":"CURTAIN_CLOSE","room":"主人房3"}]
    elif text == '请把2号书房的空调给关掉':
        return [{"intent":"AC_OFF","room":"2号书房"}]
    elif text == '麻烦你拉上4号办公室窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"4号办公室"}]
    elif text == '麻烦打开3号主卧的电视机':
        return [{"intent":"TV_ON","room":"3号主卧"}]
    elif text == '可以把主卧的电视给开下吗':
        return [{"intent":"TV_ON","room":"主卧"}]
    elif text == '帮忙把次卧里的空调给关掉':
        return [{"intent":"AC_OFF","room":"次卧"}]
    elif text == '给主人房的空调先关闭好吗':
        return [{"intent":"AC_OFF","room":"主人房"}]
    elif text == '请你帮我把加湿器给开一下':
        return [{"intent":"HUMIDIFIER_ON"}]
    elif text == '请先把客卫的左帘给关一下':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"客卫"}]
    elif text == '可以帮我打开起居室布窗帘吗':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"起居室"}]
    elif text == '帮我把书房新风设备先给打开':
        return [{"intent":"VENTILATOR_ON","room":"书房"}]
    elif text == '帮我把卧室里除湿机启动一下':
        return [{"intent":"DEHUMIDIFIER_ON","room":"卧室"}]
    elif text == '帮我现在就把卫生间开窗器开':
        return [{"intent":"WINDOW_OPEN","room":"卫生间"}]
    elif text == '请帮我把办公室右帘给打开下':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"办公室"}]
    elif text == '请帮我马上就把浴室电视关吧':
        return [{"intent":"TV_OFF","room":"浴室"}]
    elif text == '请赶紧帮忙开一下厨房除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"厨房"}]
    elif text == '赶紧请关下儿童房空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"儿童房"}]
    elif text == '马上就请把办公室的右帘拉上':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"办公室"}]
    elif text == '麻烦帮我拉开主人房的窗帘吧':
        return [{"intent":"CURTAIN_OPEN","room":"主人房"}]
    elif text == '帮我把主卧的窗帘现在拉开好吗':
        return [{"intent":"CURTAIN_OPEN","room":"主卧"}]
    elif text == '帮我把主卫的纱帘给我拉开一下':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"主卫"}]
    elif text == '帮我把客厅左侧窗帘先给拉开吧':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"客厅"}]
    elif text == '现在帮我把主人房风扇给开一下':
        return [{"intent":"FAN_ON","room":"主人房"}]
    elif text == '请帮我赶紧把办公室的电风扇关':
        return [{"intent":"FAN_OFF","room":"办公室"}]
    elif text == '麻烦你给主人房的左帘关一下吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"主人房"}]
    elif text == '麻烦立刻关闭一下卫生间的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"卫生间"}]
    elif text == '帮我把主卧纱窗帘给关闭一下好吗':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '给儿童房的升降晾衣架先降一下吧':
        return [{"intent":"DRYING_RACK_DOWN","room":"儿童房"}]
    elif text == '请把客厅的除湿机给我打开一下吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"客厅"}]
    elif text == '麻烦你把主卫空调机现在关掉好吗':
        return [{"intent":"AC_OFF","room":"主卫"}]
    elif text == '麻烦你把卧室的晾衣架现在升起来':
        return [{"intent":"DRYING_RACK_UP","room":"卧室"}]
    elif text == '先打开办公室右帘再打开厨房新风机':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"办公室"},{"intent":"VENTILATOR_ON","room":"厨房"}]
    elif text == '现在就麻烦打开客卫的空气净化器吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"客卫"}]
    elif text == '请帮我马上就把办公室的纱帘拉上吧':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"办公室"}]
    elif text == '麻烦你把儿童房的净化器先关闭一下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"儿童房"}]
    elif text == 'turn the volume to 20 in the kitchen for the media player':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"kitchen","value":20}]
    elif text == 'Increase the humidifier intensity by 28% in the living room.':
        return [{"delta":28,"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room"}]
    elif text == 'Set the interval of the aromatherapy in the store room to 90':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"store room","value":90}]
    elif text == 'change the volume to 30 in the bathroom for the media player':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"bathroom","value":30}]
    elif text == '先把厨房窗户关闭，再把主卫空气净化器关闭':
        return [{"intent":"WINDOW_CLOSE","room":"厨房"},{"intent":"AIR_PURIFIER_OFF","room":"主卫"}]
    elif text == 'Set the volume of the media player in the garage to one hundred%.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":100}]
    elif text == 'Decrease the volume of the media player in the dining room by 22%.':
        return [{"delta":-22,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"dining room"}]
    elif text == '主卫的空调先打开，接着关闭同一个房间的晾衣架':
        return [{"intent":"AC_ON","room":"主卫"},{"intent":"DRYING_RACK_UP","room":"主卫"}]
    elif text == 'Raise the temperature of the heating in the corridor by 13 degrees.':
        return [{"delta":13,"intent":"HEATING_SET_TEMPERATURE","room":"corridor"}]
    elif text == 'decrease the intensity by 37 percent in the aromatherapy of the foyer':
        return [{"delta":-37,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Decrease the intensity of the humidifier on the balcony by thirty-nine%.':
        return [{"delta":-39,"intent":"HUMIDIFIER_SET_INTENSITY","room":"balcony"}]
    elif text == 'adjust the curtains in the kitchen by increasing the degree by 10 percent':
        return [{"delta":10,"intent":"CURTAIN_SET_DEGREE","room":"kitchen"}]
    elif text == 'decrease the interval of the aromatherapy in the store room by 14 seconds':
        return [{"delta":-14,"intent":"AROMATHERAPY_SET_INTERVAL","room":"store room"}]
    elif text == 'Adjust the curtain degree to 40 on the balcony and turn on the humidifier.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":40},{"intent":"HUMIDIFIER_ON"}]
    elif text == 'lower the temperature by 5 degrees in the corridor for the air conditioner':
        return [{"delta":-5,"intent":"AC_SET_TEMPERATURE","room":"corridor"}]
    elif text == 'increase the temperature by 1 degrees on the air conditioner in the corridor':
        return [{"delta":1,"intent":"AC_SET_TEMPERATURE","room":"corridor"}]
    elif text == 'Increase the intensity of the dehumidifier in the living room to thirty-two%.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":32}]
    elif text == 'Decrease the intensity of the aromatherapy device in the garage by 14 percent.':
        return [{"delta":-14,"intent":"AROMATHERAPY_SET_INTENSITY","room":"garage"}]
    elif text == 'Further decrease the air conditioner temperature in the bathroom by 2 degrees.':
        return [{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Increase the temperature by five degrees with the air conditioner in the foyer.':
        return [{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"foyer"}]
    elif text == 'Stop the vacuum robot, adjust the curtain temperature to 30 degrees in the balcony.':
        return [{"intent":"ROBOT_VACUUM_STOP"},{"intent":"CURTAIN_SET_TEMPERATURE","room":"balcony","value":30}]
    elif text == 'Turn on the aromatherapy device in the living room, set the vacuum robot to sleep mode.':
        return [{"intent":"AROMATHERAPY_ON","room":"living room"},{"intent":"ROBOT_VACUUM_SET_MODE","value":"sleep"}]
    elif text == 'Adjust the degree of the curtain in the master bedroom to 10 and start the vacuum robot.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":10},{"intent":"ROBOT_VACUUM_START"}]
    elif text == 'Set the curtain in the master bedroom to 0 degrees and turn on the fan in the dining room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":0},{"intent":"FAN_ON","room":"dining room"}]
    elif text == 'Turn off the aromatherapy device in the corridor and set the store room light brightness to 50.':
        return [{"intent":"AROMATHERAPY_OFF","room":"corridor"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":50}]
    elif text == 'Set the brightness of the light to 10 in the bathroom, turn on the air purifiers in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":10},{"intent":"AIR_PURIFIER_ON","room":"master bedroom"}]
    elif text == 'Turn off the garage light and decrease the temperature of the heating in the living room by 23 degrees.':
        return [{"intent":"LIGHT_OFF","room":"garage"},{"delta":-23,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Open the curtains in the master bedroom, and set the heating temperature in the study room to 29 degrees.':
        return [{"intent":"CURTAIN_OPEN","room":"master bedroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":29}]
    elif text == 'Close the blinds in the dining room and decrease the intensity of the humidifier in the dining room by 1%.':
        return [{"intent":"BLINDS_CLOSE","room":"dining room"},{"delta":-1,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Lower the heating temperature in the bathroom by 12 degrees and dim the lights in the master bedroom by 53%.':
        return [{"delta":-12,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"},{"delta":-53,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"}]
    elif text == 'Set the fan swing to the middle in the study room and play the media on the media player in the living room.':
        return [{"intent":"FAN_SET_SWING","room":"study room","value":"middle"},{"intent":"MEDIA_PLAYER_PLAY","room":"living room"}]
    elif text == 'Set the intensity of the dehumidifiers in the study room to 0 and turn off the aromatherapy in the corridor.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":0},{"intent":"AROMATHERAPY_OFF","room":"corridor"}]
    elif text == 'Turn off the air purifiers in the study room and decrease the brightness of the light by 34% in the kitchen.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"study room"},{"delta":-34,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Turn on the light in the garage, decrease the temperature of the heating in the master bedroom by 9 degrees.':
        return [{"intent":"LIGHT_ON","room":"garage"},{"delta":-9,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Change the brightness of the light in the store room to 40 and empty the trash in the kitchen by packing it up.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":40},{"intent":"TRASH_PACK","room":"kitchen"}]
    elif text == 'Close the curtains on the balcony completely and decrease the volume of the media player on the balcony by 44%.':
        return [{"intent":"CURTAIN_CLOSE","room":"balcony"},{"delta":-44,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"}]
    elif text == 'Set the heating temperature in the master bedroom to 26 degrees, and set the heating temperature to 21 degrees.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":26},{"intent":"HEATING_SET_TEMPERATURE","value":21}]
    elif text == 'Adjust the brightness of the light to 20, and set the temperature to 28 on the air conditioner in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","value":20},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":28}]
    elif text == 'Turn on the air purifiers in the study room, increase the aromatherapy interval by 15 seconds in the guest bedroom.':
        return [{"intent":"AIR_PURIFIER_ON","room":"study room"},{"delta":15,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"}]
    elif text == "Increase the curtain's degree by 10% in the master bedroom and set the volume of the media player in the garage to 60.":
        return [{"delta":10,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":60}]
    elif text == 'Adjust the heating temperature in the study room to 27 degrees and adjust the fan in the living room to swing downwards.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":27},{"intent":"FAN_SET_SWING","room":"living room","value":"down"}]
    elif text == 'Set the volume of the media player in the garage to 0 and set the interval of the aromatherapy to 10 in the guest bedroom.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":0},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom","value":10}]
    elif text == 'Set the air conditioner temperature to 24 in the living room and adjust the volume of the media player in the garage to 40.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":24},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":40}]
    elif text == 'Close the curtains in the study room at 90 degrees and reduce the intensity of the aromatherapy in the master bedroom by 56%.':
        return [{"intent":"CURTAIN_CLOSE","room":"study room"},{"delta":-56,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Set the brightness of the light in the store room to 50, decrease the brightness of the light by 1 percent in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":50},{"delta":-1,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"}]
    elif text == 'Decrease the brightness of the light in the kitchen by 43%, set the fan speed of the air conditioner in the study room to high.':
        return [{"delta":-43,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"AC_SET_FAN_SPEED","room":"study room","value":"high"}]
    elif text == 'Set the heating temperature to 26 degrees in the guest bedroom, increase the heating temperature in the living room by 2 degrees.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":26},{"delta":2,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Increase the brightness of the lights by 73% in the dining room and increase the curtain opening degree by 90% in the master bedroom.':
        return [{"delta":73,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Set the intensity of the humidifier to 70 in the master bedroom and adjust the heating temperature to 25 degrees in the master bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":70},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":25}]
    elif text == 'Decrease the light brightness in the dining room by 50 percent and increase the degree of the curtain by 100 percent in the guest bedroom.':
        return [{"delta":-50,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Decrease the brightness of the light by 50% in the living room, increase the air conditioner temperature by 2 degrees in the master bedroom.':
        return [{"delta":-50,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"delta":2,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Raise the swing level of the air conditioner in the master bedroom by 1 level and adjust the brightness to 57 in the corridor for the light.':
        return [{"delta":-1,"intent":"AC_SET_SWING","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":57}]
    elif text == 'Increase the intensity of the aromatherapy in the guest bedroom by 64% and increase the intensity of the humidifier in the master bedroom by 79.':
        return [{"delta":64,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"},{"delta":79,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Increase the temperature of the heating in the guest bedroom by 12 degree and decrease the intensity of the humidifier by 62% in the store room.':
        return [{"delta":12,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-62,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Decrease the air conditioner temperature in the master bedroom by 21 degrees and increase the brightness of the light to 70 in the master bedroom.':
        return [{"delta":-21,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":70}]
    elif text == 'Adjust the intensity of the humidifier in the master bedroom to 10% and increase the air conditioner temperature by 5 degrees in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":10},{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Lower the temperature of the air conditioner in the living room by 5 degree and decrease the intensity of the humidifier by 66% in the master bedroom.':
        return [{"delta":-5,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"delta":-66,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Increase the fan speed of the air conditioner by 1 level in the guest bedroom, and decrease the intensity of the humidifier by 20 percent in the study room.':
        return [{"delta":1,"intent":"AC_SET_FAN_SPEED","room":"guest bedroom"},{"delta":-20,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Decrease the fan speed of the air purifiers by 1 level in the guest bedroom, decrease the temperature of the air conditioner in the master bedroom by 9 degrees.':
        return [{"delta":-1,"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"guest bedroom"},{"delta":-9,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the interval of the aromatherapy device in the living room to 30 seconds and increase the intensity of the aromatherapy device by 47% in the master bedroom.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room","value":30},{"delta":47,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    return "UNKNOWN"

def rules_00008(text):
    if text == '开启办公室空调吧':
        return [{"intent":"AC_ON","room":"办公室"}]
    elif text == '帮我拉开客卫的右帘':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"客卫"}]
    elif text == '现在关一下客厅风扇':
        return [{"intent":"FAN_OFF","room":"客厅"}]
    elif text == '请赶紧关下书房空调':
        return [{"intent":"AC_OFF","room":"书房"}]
    elif text == '4号工作室的纱帘拉开':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"4号工作室"}]
    elif text == '先把客厅开窗器给关掉':
        return [{"intent":"WINDOW_CLOSE","room":"客厅"}]
    elif text == '卧室的电扇先关闭好吗':
        return [{"intent":"FAN_OFF","room":"卧室"}]
    elif text == '把客卫右侧窗帘关下吧':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"客卫"}]
    elif text == '把电视赶紧开一下好吗':
        return [{"intent":"TV_ON"}]
    elif text == '茶室，新风机组关一下':
        return [{"intent":"VENTILATOR_OFF","room":"茶室"}]
    elif text == '这会儿关闭客卧电风扇':
        return [{"intent":"FAN_OFF","room":"客卧"}]
    elif text == '麻烦把客卫纱帘拉上。':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"客卫"}]
    elif text == '打开一下浴室2号的电视':
        return [{"intent":"TV_ON","room":"浴室2号"}]
    elif text == '麻烦你开3号客卫的空调':
        return [{"intent":"AC_ON","room":"3号客卫"}]
    elif text == '把主卫的电视机先打开下':
        return [{"intent":"TV_ON","room":"主卫"}]
    elif text == '现在就开一下主卧除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卧"}]
    elif text == '给主人房纱窗帘拉开下吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"主人房"}]
    elif text == '请现在关下厨房的开窗器':
        return [{"intent":"WINDOW_CLOSE","room":"厨房"}]
    elif text == '马上就把卫生间左帘开吧':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"卫生间"}]
    elif text == '帮我把书房1号左帘关上吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"书房1号"}]
    elif text == '请帮我开1号次卧的除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"1号次卧"}]
    elif text == '请帮我开一下3号客卫右帘':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"3号客卫"}]
    elif text == '请把主卧2的晾衣架给放下':
        return [{"intent":"DRYING_RACK_DOWN","room":"主卧2"}]
    elif text == '可以帮我拉开下次卧的右帘':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"次卧"}]
    elif text == '帮我把空净赶紧关闭下好吗':
        return [{"intent":"AIR_PURIFIER_OFF"}]
    elif text == '立刻给我拉上一下书房窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"书房"}]
    elif text == '给我现在打开主卫的电风扇':
        return [{"intent":"FAN_ON","room":"主卫"}]
    elif text == '能不能把客卫的晾衣架放下':
        return [{"intent":"DRYING_RACK_DOWN","room":"客卫"}]
    elif text == '请帮我先把儿童房的左帘关':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '请帮我把卫生间电视关掉。':
        return [{"intent":"TV_OFF","room":"卫生间"}]
    elif text == '马上就给我开一下客卫空调':
        return [{"intent":"AC_ON","room":"客卫"}]
    elif text == '请你把3号客卧的除湿机打开':
        return [{"intent":"DEHUMIDIFIER_ON","room":"3号客卧"}]
    elif text == '麻烦关闭一下主人房2的空调':
        return [{"intent":"AC_OFF","room":"主人房2"}]
    elif text == '把主人房升降晾衣架赶紧升起':
        return [{"intent":"DRYING_RACK_UP","room":"主人房"}]
    elif text == '给我把主卫那边的电风扇关掉':
        return [{"intent":"FAN_OFF","room":"主卫"}]
    elif text == '能不能把次卧的空调打开一下':
        return [{"intent":"AC_ON","room":"次卧"}]
    elif text == '马上帮我关一下儿童房的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '马上请打开一下主卫的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"主卫"}]
    elif text == '帮我把主卧4号空气净化器给开':
        return [{"intent":"AIR_PURIFIER_ON","room":"主卧4号"}]
    elif text == '帮忙把办公室纱帘给关闭一下吧':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"办公室"}]
    elif text == '帮我把儿童房的纱窗帘赶紧打开':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"儿童房"}]
    elif text == '影音室的新风机组给我关掉一下':
        return [{"intent":"VENTILATOR_OFF","room":"影音室"}]
    elif text == '给我把卫生间的窗帘拉开一下吧':
        return [{"intent":"CURTAIN_OPEN","room":"卫生间"}]
    elif text == '请帮我把办公室那边布帘关闭。':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"办公室"}]
    elif text == '麻烦你帮忙把主卫晾衣架给升起':
        return [{"intent":"DRYING_RACK_UP","room":"主卫"}]
    elif text == '麻烦你把主卧空净先给关闭下吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"主卧"}]
    elif text == '麻烦你把浴室的风扇先给开一下':
        return [{"intent":"FAN_ON","room":"浴室"}]
    elif text == '能不能给我把主卫的风扇给关一下':
        return [{"intent":"FAN_OFF","room":"主卫"}]
    elif text == '请先关闭一下，起居室的左边窗帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"起居室"}]
    elif text == 'Set the curtain degree in the foyer to fifteen.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"foyer","value":15}]
    elif text == '麻烦你帮忙把餐厅的除湿机给打开下':
        return [{"intent":"DEHUMIDIFIER_ON","room":"餐厅"}]
    elif text == '先把卧室风扇关闭，再把厨房窗帘关闭':
        return [{"intent":"FAN_OFF","room":"卧室"},{"intent":"CURTAIN_CLOSE","room":"厨房"}]
    elif text == 'Set the volume to 67 on the media player in the foyer.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"foyer","value":67}]
    elif text == 'Set the water heater temperature on the balcony to 90.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"balcony","value":90}]
    elif text == 'set the brightness of the light in the balcony to 35. Also':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":35}]
    elif text == 'Decrease the humidifier intensity by 69% in the study room.':
        return [{"delta":-69,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Set the intensity of the aromatherapy on the balcony to 15%.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":15}]
    elif text == '帮我关闭餐厅除湿机，接着打开工作室晾衣架':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"餐厅"},{"intent":"DRYING_RACK_DOWN","room":"工作室"}]
    elif text == 'Increase the store room heating temperature by eight degrees.':
        return [{"delta":8,"intent":"HEATING_SET_TEMPERATURE","room":"store room"}]
    elif text == 'Raise the media player volume by twenty-eight% in the kitchen.':
        return [{"delta":28,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"kitchen"}]
    elif text == '帮我关闭次卧空气净化器，接着打开主卧电视机':
        return [{"intent":"AIR_PURIFIER_OFF","room":"次卧"},{"intent":"TV_ON","room":"主卧"}]
    elif text == 'Set the water heater temperature to thirty-nine in the bathroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"bathroom","value":39}]
    elif text == 'Adjust the temperature to 97 for the water heater in the kitchen.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":97}]
    elif text == 'Set the interval of the aromatherapy on the bathroom to 44 seconds':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"bathroom","value":44}]
    elif text == 'Lower the temperature of the heating in the bathroom to 17 degrees.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":17}]
    elif text == 'Increase the intensity of the humidifier to ninety-nine% in the foyer.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"foyer","value":99}]
    elif text == 'Open the curtains in the bathroom by increasing their openness by 40%.':
        return [{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"bathroom"}]
    elif text == 'Increase the temperature to 23 degrees for the heating in the bathroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":23}]
    elif text == 'Set the degree of the curtain on the balcony to 40 and turn off the lights.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":40},{"intent":"LIGHT_OFF"}]
    elif text == 'Decrease the intensity of the dehumidifiers by eighty-six percent in the foyer.':
        return [{"delta":-86,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"foyer"}]
    elif text == 'Increase the intensity of the dehumidifiers in the dining room to eighty-nine%.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":89}]
    elif text == 'Increase the temperature by seven degrees in the garage for the heating system.':
        return [{"delta":7,"intent":"HEATING_SET_TEMPERATURE","room":"garage"}]
    elif text == 'Set the temperature of the heating to decrease by 13 degrees in the store room.':
        return [{"delta":-13,"intent":"HEATING_SET_TEMPERATURE","room":"store room"}]
    elif text == 'Increase the volume of the media player by nineteen percent in the master bedroom.':
        return [{"delta":19,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Set the temperature of the air conditioner in the living room to twenty-seven degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":27}]
    elif text == 'Set the light brightness to 10 in the study room and fully close the blinds in the bathroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":10},{"intent":"BLINDS_CLOSE","room":"bathroom"}]
    elif text == 'Turn on the light in the living room and raise the media player volume by 55% in the garage.':
        return [{"intent":"LIGHT_ON","room":"living room"},{"delta":55,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Turn on the light in the bathroom, set the air conditioner swing to up in the master bedroom.':
        return [{"intent":"LIGHT_ON","room":"bathroom"},{"intent":"AC_SET_SWING","room":"master bedroom","value":"up"}]
    elif text == 'Set the intensity of the humidifier in the dining room to 60 and turn off the fan in the study room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":60},{"intent":"FAN_OFF","room":"study room"}]
    elif text == 'Set the intensity of the humidifier to 90% and increase the curtain openness by 30% in the study room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","value":90},{"delta":30,"intent":"CURTAIN_SET_DEGREE","room":"study room"}]
    elif text == 'Decrease the brightness of the lights in the study room by 56% and close the curtain in the study room.':
        return [{"delta":-56,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"CURTAIN_CLOSE","room":"study room"}]
    elif text == 'Set the brightness of the light to 33 in the garage and turn off the air purifiers in the guest bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":33},{"intent":"AIR_PURIFIER_OFF","room":"guest bedroom"}]
    elif text == 'Set the air purifiers in the master bedroom to sleep mode, and set the fan to swing up in the dining room.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"master bedroom","value":"sleep"},{"intent":"FAN_SET_SWING","room":"dining room","value":"up"}]
    elif text == 'Turn off the air purifiers in the store room and then increase the light brightness by 75% in the master bedroom.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"store room"},{"delta":75,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"}]
    elif text == 'Turn off the aromatherapy device in the corridor and adjust the dehumidifier intensity in the dining room to 90%.':
        return [{"intent":"AROMATHERAPY_OFF","room":"corridor"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":90}]
    elif text == 'Adjust the curtain in the study room to 30 degrees, adjust the air conditioner to swing down in the guest bedroom.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":30},{"intent":"AC_SET_SWING","room":"guest bedroom","value":"down"}]
    elif text == 'Decrease the brightness of the light in the guest bedroom by 30 percent and pause the media player on the balcony.':
        return [{"delta":-30,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_PAUSE","room":"balcony"}]
    elif text == 'Turn off the aromatherapy in the master bedroom and reduce the brightness of the light in the foyer by 52 percent.':
        return [{"intent":"AROMATHERAPY_OFF","room":"master bedroom"},{"delta":-52,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Turn off the heating in the master bedroom, increase the interval of the aromatherapy in the corridor by 5 seconds.':
        return [{"intent":"HEATING_OFF","room":"master bedroom"},{"delta":5,"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor"}]
    elif text == 'Decrease the light brightness by 42% in the corridor and set the intensity of the humidifier in the store room to 80.':
        return [{"delta":-42,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":80}]
    elif text == 'Set the brightness of the light to 0 in the bathroom, adjust the volume of the media player in the master bedroom to 20.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":0},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":20}]
    elif text == 'Decrease the volume of the media player on the balcony by 1 percent, set the brightness of the light to 20 in the kitchen.':
        return [{"delta":-1,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":20}]
    elif text == 'Raise the curtain in the study room by 10 percent and increase the aromatherapy interval by 44 seconds in the guest bedroom.':
        return [{"delta":10,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"delta":44,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"}]
    elif text == 'Raise the curtain degree by 20% in the guest bedroom, and adjust the volume of the media player to 100 in the master bedroom.':
        return [{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":100}]
    elif text == 'Set the brightness of the light to 60 in the guest bedroom, set the intensity of the aromatherapy in the guest bedroom to 20.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":60},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":20}]
    elif text == 'Set the temperature of the water heater to 55 degrees in the kitchen and adjust the curtain in the guest bedroom to 0 degree.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":55},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":0}]
    elif text == 'Set the volume of the media player to 100 in the balcony, and adjust the brightness of the light in the master bedroom to 20.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":100},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":20}]
    elif text == 'Change the heating temperature to 30 degrees in the bathroom and set the brightness to 70 for the light in the master bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":30},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":70}]
    elif text == 'Increase the curtain degree on the balcony by 60 percent and adjust the heating temperature in the guest bedroom to 26 degrees.':
        return [{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"balcony"},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":26}]
    elif text == 'Decrease the brightness of the bathroom light by 34 percent and set the intensity of the dehumidifiers to 90 in the dining room.':
        return [{"delta":-34,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":90}]
    elif text == 'Decrease the light brightness by 26 percent in the bathroom and change the mode of the dehumidifiers in the study room to sleep.':
        return [{"delta":-26,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"DEHUMIDIFIER_SET_MODE","room":"study room","value":"sleep"}]
    elif text == 'Increase the temperature of the heating in the study room by 20 degrees and set the brightness of the light to 80 in the garage.':
        return [{"delta":20,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":80}]
    elif text == 'Set the intensity of the humidifier to 50 in the store room, set the temperature of the heating in the study room to 29 degrees.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":50},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":29}]
    elif text == 'Adjust the brightness of the light to 70 in the foyer and adjust the air conditioner temperature in the study room to 27 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":70},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":27}]
    elif text == 'Adjust the temperature of the air conditioner to 16 in the living room and set the heating temperature to 29 in the master bedroom.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":16},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":29}]
    elif text == 'Decrease the intensity of the aromatherapy device in the corridor by 56 percent and set the curtain degree in the guest bedroom to 40.':
        return [{"delta":-56,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":40}]
    elif text == 'Decrease the volume by 29% on the balcony for the media player and increase the brightness of the light by 54 percent in the store room.':
        return [{"delta":-29,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":54,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"}]
    elif text == 'Increase the volume of the media player by 50% in the living room, increase the intensity of the dehumidifiers in the study room by 40%.':
        return [{"delta":50,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"delta":40,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Lower the air conditioner temperature in the master bedroom by 2 degrees, and set the heating temperature to 29 degrees in the bathroom.':
        return [{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":29}]
    elif text == 'Set the aromatherapy interval to 30 minutes on the balcony and increase the intensity of the aromatherapy by 64 percent in the corridor.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":1800},{"delta":64,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"}]
    elif text == 'Raise the air conditioner temperature in the study room by 12 degree and adjust the volume of the media player to 20 in the master bedroom.':
        return [{"delta":12,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":20}]
    elif text == 'Raise the air conditioner temperature in the living room by 14 degrees and increase the brightness of the light by 12% in the guest bedroom.':
        return [{"delta":14,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"delta":12,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Set the intensity of the humidifier to 40 in the study room, and decrease the air conditioner temperature in the guest bedroom by 2 degrees.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":40},{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Decrease the intensity of the humidifier in the dining room by 21 percent and increase the brightness of the light by 11 percent in the master bedroom.':
        return [{"delta":-21,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"delta":11,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"}]
    elif text == 'Pack the trash in the kitchen, set the intensity of aromatherapy in the corridor to 86, and increase the intensity of the aromatherapy in the master bedroom by 37%.':
        return [{"intent":"TRASH_PACK","room":"kitchen"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":86},{"delta":37,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Reduce the brightness of the light by 76% in the kitchen, decrease the volume of the media player on the balcony by 71%, turn off the lights, and set the fan in the dining room to swing in the middle position.':
        return [{"delta":-76,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"delta":-71,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"LIGHT_OFF"},{"intent":"FAN_SET_SWING","room":"dining room","value":"middle"}]
    elif text == 'Decrease the intensity of the humidifier by 41 percent in the study room and close the blinds in the kitchen, turn off the lights in the dining room, and switch the dehumidifiers to auto mode in the master bedroom.':
        return [{"delta":-41,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"BLINDS_CLOSE","room":"kitchen"},{"intent":"LIGHT_OFF","room":"dining room"},{"intent":"DEHUMIDIFIER_SET_MODE","room":"master bedroom","value":"auto"}]
    elif text == 'Set the volume of the media player in the living room to 80, lower the temperature of the heating in the living room by 20 degrees, increase the humidifier intensity to 40 in the dining room, and open the curtains in the study room fully.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":80},{"delta":-20,"intent":"HEATING_SET_TEMPERATURE","room":"living room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":40},{"intent":"CURTAIN_OPEN","room":"study room"}]
    elif text == 'Lower the air conditioner temperature in the study room by 21 degree, set the brightness of the foyer light to 10, increase the curtain degree on the balcony by 60 percent, and increase the air conditioner temperature by 27 degrees in the guest bedroom.':
        return [{"delta":-21,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":10},{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"balcony"},{"delta":27,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Decrease the intensity of the aromatherapy in the master bedroom by 38 percent, increase the intensity of the humidifier by 4% in the dining room, turn off the light in the master bedroom, and adjust the aromatherapy interval in the master bedroom to 10.':
        return [{"delta":-38,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"},{"delta":4,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"intent":"LIGHT_OFF","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":10}]
    elif text == 'Adjust the degree of the curtain to 20 in the master bedroom, decrease the brightness of the light in the foyer by 78 percent, lower the brightness of the light on the balcony by 13%, and increase the intensity of the humidifier by 62% in the master bedroom.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":20},{"delta":-78,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"delta":-13,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"delta":62,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Decrease the air conditioner temperature in the guest bedroom by 25 degrees, set the curtain degree to 20 in the study room, increase the intensity of the humidifier in the study room by 96%, and increase the heating temperature by 7 degrees in the living room.':
        return [{"delta":-25,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":20},{"delta":96,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"delta":7,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Decrease the intensity of the dehumidifier in the study room by 1%, increase the temperature of the air conditioner in the study room by 28 degree, adjust the curtain position to 100 degrees in the study room, and turn off the air conditioner in the guest bedroom.':
        return [{"delta":-1,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"},{"delta":28,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":100},{"intent":"AC_OFF","room":"guest bedroom"}]
    elif text == 'Change the fan swing direction to down in the living room, increase the curtain degree by 50 percent in the living room, turn on the aromatherapy in the corridor, increase the brightness of the light in the corridor by 43 percent, and set the brightness to 30 in the guest bedroom for the light.':
        return [{"intent":"FAN_SET_SWING","room":"living room","value":"down"},{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"AROMATHERAPY_ON","room":"corridor"},{"delta":43,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":30}]
    elif text == 'Turn on the fan in the kitchen, set the brightness of the light to 60% in the living room, set the brightness of the lights to 70 in the bathroom, decrease the temperature of the air conditioner by 11 degrees in the master bedroom, and raise the intensity of the humidifier in the guest bedroom by 76 percent.':
        return [{"intent":"FAN_ON","room":"kitchen"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":60},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":70},{"delta":-11,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":76,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Set the temperature of the air conditioner to 20 in the guest bedroom, lower the brightness of the light in the corridor by 34%, raise the intensity of the humidifier by 7% in the study room, adjust the brightness of the lights in the study room to 14, and adjust the curtain position to 90 degrees in the study room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":20},{"delta":-34,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"},{"delta":7,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":14},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":90}]
    elif text == 'Increase the temperature of the air conditioner by 5 degrees in the living room, decrease the interval of the aromatherapy device in the guest bedroom by 5 seconds, turn on the humidifier in the dining room, decrease the heating temperature in the living room by 17 degree, set the volume to 100 in the garage for the media player, decrease the brightness of the light in the bathroom by 12%, and increase the interval of the aromatherapy by 22 seconds in the living room.':
        return [{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"delta":-5,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"},{"intent":"HUMIDIFIER_ON","room":"dining room"},{"delta":-17,"intent":"HEATING_SET_TEMPERATURE","room":"living room"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":100},{"delta":-12,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"delta":22,"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room"}]
    return "UNKNOWN"

def rules_00009(text):
    if text == '麻烦开客厅1左帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"客厅1"}]
    elif text == '请关掉书房的右帘':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"书房"}]
    elif text == '现在关闭主人房2布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"主人房2"}]
    elif text == '把次卧的纱帘给拉上吧':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"次卧"}]
    elif text == '请马上就关下主卫窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"主卫"}]
    elif text == '帮我把厨房的电扇先关了':
        return [{"intent":"FAN_OFF","room":"厨房"}]
    elif text == '把书房电扇现在关上好吗':
        return [{"intent":"FAN_OFF","room":"书房"}]
    elif text == '方便的话请开客厅的空调':
        return [{"intent":"AC_ON","room":"客厅"}]
    elif text == '请把空调机赶紧关上好吗':
        return [{"intent":"AC_OFF"}]
    elif text == '请赶紧把主卫的电风扇开':
        return [{"intent":"FAN_ON","room":"主卫"}]
    elif text == '帮我把2号书房的窗帘关闭':
        return [{"intent":"CURTAIN_CLOSE","room":"2号书房"}]
    elif text == '现在拉开一下1号客卧窗帘':
        return [{"intent":"CURTAIN_OPEN","room":"1号客卧"}]
    elif text == '请你把客厅1号的空调关闭':
        return [{"intent":"AC_OFF","room":"客厅1号"}]
    elif text == '请帮我把卧室2号空调关闭':
        return [{"intent":"AC_OFF","room":"卧室2号"}]
    elif text == '帮我开一下主人房那边布帘':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"主人房"}]
    elif text == '拜托帮我关主浴室新风机吧':
        return [{"intent":"VENTILATOR_OFF","room":"主浴室"}]
    elif text == '给我把卧室里的新风机启动':
        return [{"intent":"VENTILATOR_ON","room":"卧室"}]
    elif text == '请帮我开启浴室空气净化器':
        return [{"intent":"AIR_PURIFIER_ON","room":"浴室"}]
    elif text == '请把客卫纱窗帘先给拉开吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卫"}]
    elif text == '麻烦先把办公室开窗器打开':
        return [{"intent":"WINDOW_OPEN","room":"办公室"}]
    elif text == '帮我打开一下4号儿童房左帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"4号儿童房"}]
    elif text == '帮我把浴室的电风扇给我关上':
        return [{"intent":"FAN_OFF","room":"浴室"}]
    elif text == '把主浴室空气清新机先给我开':
        return [{"intent":"AIR_PURIFIER_ON","room":"主浴室"}]
    elif text == '把客卫的空气净化机给开下吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"客卫"}]
    elif text == '把餐厅的开窗器给关下可以吗':
        return [{"intent":"WINDOW_CLOSE","room":"餐厅"}]
    elif text == '现在请帮忙关一下主卧除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"主卧"}]
    elif text == '现在请帮忙拉上一下客卫左帘':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"客卫"}]
    elif text == '衣帽间的新风机组给我关上吧':
        return [{"intent":"VENTILATOR_OFF","room":"衣帽间"}]
    elif text == '这会儿请拉上一下次卧的右帘':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"次卧"}]
    elif text == '麻烦把衣帽间空调给打开一下':
        return [{"intent":"AC_ON","room":"衣帽间"}]
    elif text == '可以把客卫1号空气净化器开吗':
        return [{"intent":"AIR_PURIFIER_ON","room":"客卫1号"}]
    elif text == '请把主人房空净先给关闭一下吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"主人房"}]
    elif text == '能帮忙把儿童房1的加湿机关闭吗':
        return [{"intent":"HUMIDIFIER_OFF","room":"儿童房1"}]
    elif text == '请把主人房2号的除湿机给关一下':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"主人房2号"}]
    elif text == 'Set the garage dehumidifiers intensity to 3%.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"garage","value":3}]
    elif text == '先打开次卧除湿机再关闭卧室电视':
        return [{"intent":"DEHUMIDIFIER_ON","room":"次卧"},{"intent":"TV_OFF","room":"卧室"}]
    elif text == '能帮我把儿童房新风机给关闭一下吗':
        return [{"intent":"VENTILATOR_OFF","room":"儿童房"}]
    elif text == '这会儿请帮我把卫生间除湿机开一下':
        return [{"intent":"DEHUMIDIFIER_ON","room":"卫生间"}]
    elif text == 'Turn the intensity of the humidifier down by 38%.':
        return [{"delta":-38,"intent":"HUMIDIFIER_SET_INTENSITY"}]
    elif text == 'set the degree of the curtain to 10 in the store room':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"store room","value":10}]
    elif text == '帮我关闭客卫纱帘，接着打开次卧除湿机':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"客卫"},{"intent":"DEHUMIDIFIER_ON","room":"次卧"}]
    elif text == 'Increase the volume of the media player by three percent.':
        return [{"delta":3,"intent":"MEDIA_PLAYER_SET_VOLUME"}]
    elif text == 'Set the balcony air conditioner temperature to 19 degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"balcony","value":19}]
    elif text == 'Adjust the curtain position in the dining room to 79 degrees.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"dining room","value":79}]
    elif text == 'Change the aromatherapy interval to 24 minutes in the kitchen.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"kitchen","value":1440}]
    elif text == 'Raise the volume of the media player in the study room by 70%.':
        return [{"delta":70,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"study room"}]
    elif text == 'Increase the volume of the media player by 55 percent on the foyer':
        return [{"delta":55,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"foyer"}]
    elif text == 'Increase the intensity of the dehumidifier by eight% in the living room.':
        return [{"delta":8,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room"}]
    elif text == 'raise the intensity by 77 percent in the aromatherapy device in the foyer':
        return [{"delta":77,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Pause the media player and turn on the aromatherapy device in the corridor.':
        return [{"intent":"MEDIA_PLAYER_PAUSE"},{"intent":"AROMATHERAPY_ON","room":"corridor"}]
    elif text == 'Set the temperature of the heating device in the foyer to eighteen degrees.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"foyer","value":18}]
    elif text == 'Increase the aromatherapy intensity by eighty-three percent in the store room.':
        return [{"delta":83,"intent":"AROMATHERAPY_SET_INTENSITY","room":"store room"}]
    elif text == '主人房1的抽湿机先打开，接着关闭同一个房间的电动晾衣架':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主人房1"},{"intent":"DRYING_RACK_UP","room":"主人房1"}]
    elif text == 'Turn on the heating in the study room and raise the curtain on the balcony by 70 percent.':
        return [{"intent":"HEATING_ON","room":"study room"},{"delta":70,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Set the curtain to 80 degrees and switch the dehumidifiers to sleep mode in the living room.':
        return [{"intent":"CURTAIN_SET_DEGREE","value":80},{"intent":"DEHUMIDIFIER_SET_MODE","room":"living room","value":"sleep"}]
    elif text == 'Set the curtain opening degree to 80 in the study room and turn off the lights in the store room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":80},{"intent":"LIGHT_OFF","room":"store room"}]
    elif text == 'Turn on the heating in the living room, set the intensity of the aromatherapy in the foyer to 20.':
        return [{"intent":"HEATING_ON","room":"living room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":20}]
    elif text == 'Set the mode of the humidifier to auto in the store room and turn off the light in the study room.':
        return [{"intent":"HUMIDIFIER_SET_MODE","room":"store room","value":"auto"},{"intent":"LIGHT_OFF","room":"study room"}]
    elif text == 'Activate sleep mode on the air purifiers in the guest bedroom and turn off the light in the garage.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"guest bedroom","value":"sleep"},{"intent":"LIGHT_OFF","room":"garage"}]
    elif text == 'Set the fan in the master bedroom to auto mode, set the brightness of the light in the garage to 60.':
        return [{"intent":"FAN_SET_MODE","room":"master bedroom","value":"auto"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":60}]
    elif text == 'Turn on the dehumidifiers in the living room, and adjust the curtain in the living room to 80 degrees.':
        return [{"intent":"DEHUMIDIFIER_ON","room":"living room"},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":80}]
    elif text == 'Decrease the brightness of the light in the kitchen by 87% and turn on the humidifier in the store room.':
        return [{"delta":-87,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"HUMIDIFIER_ON","room":"store room"}]
    elif text == 'Raise the curtain in the study room by 50% and increase the brightness of the light by 79% in the foyer.':
        return [{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"delta":79,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Set the brightness of the light in the garage to 80, set the brightness of the light to 50 in the kitchen.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":80},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":50}]
    elif text == 'Close the curtain in the master bedroom and change the volume of the media player to 40 in the living room.':
        return [{"intent":"CURTAIN_CLOSE","room":"master bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":40}]
    elif text == 'Open the curtains in the guest bedroom and adjust the temperature of the water heater to 95 in the kitchen.':
        return [{"intent":"CURTAIN_OPEN","room":"guest bedroom"},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":95}]
    elif text == 'Pack the trash in the dining room and set the swing of the air conditioner to the middle in the study room.':
        return [{"intent":"TRASH_PACK","room":"dining room"},{"intent":"AC_SET_SWING","room":"study room","value":"middle"}]
    elif text == 'Turn off the lights in the living room and set the intensity of the dehumidifier in the living room to 150%.':
        return [{"intent":"LIGHT_OFF","room":"living room"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":150}]
    elif text == 'Turn off the humidifier in the dining room and decrease the dehumidifier intensity by 4% in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_OFF","room":"dining room"},{"delta":-4,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Close the curtains in the guest bedroom, increase the intensity of the dehumidifier by 40% in the guest bedroom.':
        return [{"intent":"CURTAIN_CLOSE","room":"guest bedroom"},{"delta":40,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Set the degree of the curtain to 0 on the balcony and change the heating mode to fan only in the master bedroom.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":0},{"intent":"HEATING_SET_MODE","room":"master bedroom","value":"fan only"}]
    elif text == 'Turn on the lights in the master bedroom, decrease the intensity of the humidifier by 15% in the master bedroom.':
        return [{"intent":"LIGHT_ON","room":"master bedroom"},{"delta":-15,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Turn off the dehumidifier in the master bedroom, set the intensity of the aromatherapy in the guest bedroom to 70.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":70}]
    elif text == 'Turn off the light in the dining room, increase the intensity of the dehumidifiers by 8 percent in the study room.':
        return [{"intent":"LIGHT_OFF","room":"dining room"},{"delta":8,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Lower the air conditioner temperature in the living room by 1 degree, and play the media player in the living room.':
        return [{"delta":-1,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"MEDIA_PLAYER_PLAY","room":"living room"}]
    elif text == 'Lower the heating temperature by 62 degrees in the guest bedroom and set the brightness of the garage lights to 20.':
        return [{"delta":-62,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":20}]
    elif text == 'Set the brightness of the light in the corridor to 30, and set the air conditioner to cool mode in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":30},{"intent":"AC_SET_MODE","room":"living room","value":"cool"}]
    elif text == 'Adjust the humidifier intensity in the guest bedroom to 20 and adjust the light brightness to 60 in the living room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":20},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":60}]
    elif text == 'Increase the brightness of the light by 45 percent on the balcony and set the fan speed to high in the guest bedroom.':
        return [{"delta":45,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"intent":"FAN_SET_SPEED","room":"guest bedroom","value":"high"}]
    elif text == 'Activate the sleep mode on the humidifier in the study room, and set the light brightness to 17% in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_SET_MODE","room":"study room","value":"sleep"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":17}]
    elif text == 'Set the dehumidifier intensity to 80 in the guest bedroom and increase the brightness of the light in the foyer by 6%.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":80},{"delta":6,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Start the vacuum robot in the designated room and increase the intensity of the dehumidifiers to 40 in the study room.':
        return [{"intent":"ROBOT_VACUUM_START"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":40}]
    elif text == 'Set the interval of the aromatherapy device to 40 in the living room and turn on the aromatherapy in the guest bedroom.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room","value":40},{"intent":"AROMATHERAPY_ON","room":"guest bedroom"}]
    elif text == 'Set the air conditioner swing to the middle in the guest bedroom, set the brightness of the light to 20 in the corridor.':
        return [{"intent":"AC_SET_SWING","room":"guest bedroom","value":"middle"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":20}]
    elif text == 'Set the brightness of the light in the garage to 10, decrease the brightness of the light in the bathroom by 53 percent.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":10},{"delta":-53,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"}]
    elif text == 'Set the brightness of the light to 0 in the store room, increase the aromatherapy interval by 5 seconds in the corridor.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":0},{"delta":5,"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor"}]
    elif text == 'Set the brightness of the lights to 46 in the study room and adjust the brightness of the lights to 100% on the balcony.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":46},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":100}]
    elif text == 'Decrease the brightness of the light in the garage by 30 percent and set the fan in the guest bedroom to auto swing mode.':
        return [{"delta":-30,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"auto"}]
    elif text == 'Increase the volume of the media player by 90% in the living room and set the brightness to 30 on the light in the garage.':
        return [{"delta":90,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":30}]
    elif text == 'Set the heating temperature in the study room to 19 degrees, raise the brightness of the light by 10% in the guest bedroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":19},{"delta":10,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Turn off the air purifiers in the living room, decrease the intensity of the humidifier in the guest bedroom by 20 percent.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"living room"},{"delta":-20,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Set the intensity of the aromatherapy in the living room to 100%, increase the brightness of the light on the balcony by 4%.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":100},{"delta":4,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"}]
    elif text == 'Turn on the humidifier in the master bedroom and set the temperature of the air conditioner to 80 degrees in the master bedroom.':
        return [{"intent":"HUMIDIFIER_ON","room":"master bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":80}]
    elif text == 'Decrease the light brightness in the store room by 7 percent and increase the brightness of the light by 100% in the dining room.':
        return [{"delta":-7,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"},{"delta":100,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"}]
    elif text == 'Set the brightness of the lights to 17% in the master bedroom and increase the brightness of the light in the living room by 80%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":17},{"delta":80,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"}]
    elif text == 'Set the intensity of the dehumidifiers to 60 in the store room and decrease the volume of the media player by 73% on the balcony.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":60},{"delta":-73,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"}]
    elif text == 'Increase the volume of the media player in the living room by 61% and decrease the brightness of the light in the bathroom by 87%.':
        return [{"delta":61,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"delta":-87,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"}]
    elif text == 'Adjust the fan swing to middle in the guest bedroom and increase the air conditioner temperature in the guest bedroom by 30 degrees.':
        return [{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"middle"},{"delta":30,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Set the temperature to 18 in the living room for the air conditioner, and adjust the brightness of the light in the living room to 57%.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":18},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":57}]
    elif text == 'Decrease the fan speed of the air purifiers in the store room by 2 levels, switch the air conditioner in the master bedroom to heat mode.':
        return [{"delta":-2,"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"store room"},{"intent":"AC_SET_MODE","room":"master bedroom","value":"heat"}]
    elif text == 'Increase the temperature of the heating by 20 degrees in the master bedroom and adjust the degree of the curtain to 0 in the living room.':
        return [{"delta":20,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":0}]
    elif text == 'Set the air conditioner swing to the middle in the guest bedroom, increase the intensity of the humidifier in the study room by 82 percent.':
        return [{"intent":"AC_SET_SWING","room":"guest bedroom","value":"middle"},{"delta":82,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Set the interval of the aromatherapy in the corridor to 20 minutes and reduce the aromatherapy interval by 18 seconds in the guest bedroom.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor","value":1200},{"delta":-18,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"}]
    elif text == 'Set the water heater temperature to 100 degrees in the kitchen, decrease the air conditioner temperature by 2 degrees in the master bedroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":100},{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the intensity of the humidifier to 90% in the guest bedroom, increase the intensity of the aromatherapy device by 44% in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":90},{"delta":44,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Lower the temperature of the air conditioner to 28 degrees in the study room and increase the curtain degree by 60 percent in the guest bedroom.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":28},{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Adjust the temperature of the water heater in the kitchen to 40 and increase the interval of the aromatherapy in the guest bedroom by 41 seconds.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":40},{"delta":41,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"}]
    elif text == 'Set the temperature to 26 degrees in the guest bedroom for the heating and decrease the brightness of the light in the guest bedroom by 63 percent.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":26},{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Increase the intensity of the aromatherapy device in the master bedroom by 74% and decrease the brightness of the light in the master bedroom by 32%.':
        return [{"delta":74,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"},{"delta":-32,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"}]
    elif text == 'Increase the temperature of the air conditioner in the living room to 28 degrees and increase the brightness of the lights in the living room by 49%.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":28},{"delta":49,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"}]
    elif text == 'Decrease the interval of the aromatherapy device on the balcony by 3 seconds and raise the intensity of the humidifier in the study room by 84 percent.':
        return [{"delta":-3,"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony"},{"delta":84,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Set the humidifier intensity to 0% in the dining room, increase the intensity of the dehumidifiers in the study room to 90%, change the brightness of the light on the balcony to 80, and turn off the lights in the master bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":0},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":90},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":80},{"intent":"LIGHT_OFF","room":"master bedroom"}]
    elif text == 'Set the intensity of the aromatherapy in the master bedroom to 50, adjust the brightness to 100 in the garage for the light, set the heating temperature in the living room to 28 degrees, and increase the swing level of the air conditioner in the study room by 1 level.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":50},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":100},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":28},{"delta":1,"intent":"AC_SET_SWING","room":"study room"}]
    elif text == 'Set the temperature to 18 degrees on the heating in the living room, open the blinds in the bathroom, lower the brightness of the light in the study room by 71%, set the interval of the aromatherapy in the guest bedroom to 44, and increase the brightness of the light in the living room by 84%.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":18},{"intent":"BLINDS_OPEN","room":"bathroom"},{"delta":-71,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom","value":44},{"delta":84,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"}]
    elif text == 'Decrease the temperature of the heating device in the guest bedroom by 63 degrees, lower the air conditioner temperature by 26 degrees in the master bedroom, open the curtains in the guest bedroom, switch the air purifiers to sleep mode in the store room, and switch the humidifier to sleep mode in the living room.':
        return [{"delta":-63,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-26,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"CURTAIN_OPEN","room":"guest bedroom"},{"intent":"AIR_PURIFIER_SET_MODE","room":"store room","value":"sleep"},{"intent":"HUMIDIFIER_SET_MODE","room":"living room","value":"sleep"}]
    elif text == 'Adjust the curtain degree in the study room to 10, increase the brightness of the lights in the study room by 17 percent, increase the temperature of the heating in the living room by 8 degrees, set the light brightness in the master bedroom to 46, and decrease the brightness of the light by 58 percent on the balcony.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":10},{"delta":17,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"delta":8,"intent":"HEATING_SET_TEMPERATURE","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":46},{"delta":-58,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"}]
    elif text == 'Set the air conditioner temperature to 26 in the master bedroom, lower the air conditioner temperature in the guest bedroom by 28 degrees, set the volume to 40% on the media player in the living room, turn off the light on the balcony, decrease the aromatherapy intensity by 9% in the foyer, and increase the intensity of the humidifier by 59% in the study room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":26},{"delta":-28,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":40},{"intent":"LIGHT_OFF","room":"balcony"},{"delta":-9,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"},{"delta":59,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Adjust the humidifier intensity to 20 in the dining room, decrease the volume of the media player by 16% on the balcony, increase the brightness of the light in the kitchen by 34 percent, decrease the temperature of the heating by 64 degrees in the guest bedroom, increase the curtain in the living room by 90 percent, and turn off the humidifier in the store room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":20},{"delta":-16,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":34,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"delta":-64,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"HUMIDIFIER_OFF","room":"store room"}]
    elif text == 'Increase the air conditioner temperature in the living room by 30 degree, set the humidifier intensity to 90 in the study room, set the curtain degree to 40 on the balcony, decrease the heating temperature in the master bedroom by 56 degree, raise the curtain in the guest bedroom to 70 degrees, increase the intensity of the humidifier by 67% in the dining room, and decrease the light brightness by 26% on the balcony.':
        return [{"delta":30,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":90},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":40},{"delta":-56,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":70},{"delta":67,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"},{"delta":-26,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"}]
    return "UNKNOWN"

def rules_0000a(text):
    if text == '关闭书房3号窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"书房3号"}]
    elif text == '工作室4号空调关':
        return [{"intent":"AC_OFF","room":"工作室4号"}]
    elif text == '把主卧窗帘现在关闭':
        return [{"intent":"CURTAIN_CLOSE","room":"主卧"}]
    elif text == '给主卧的除湿机先开':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卧"}]
    elif text == '把客卧布帘现在关上吧':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '把工作室风扇开下好吗':
        return [{"intent":"FAN_ON","room":"工作室"}]
    elif text == '请先把客卫纱帘给打开':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卫"}]
    elif text == '请关茶室里面的除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"茶室"}]
    elif text == '卫生间1号的加湿器打开':
        return [{"intent":"HUMIDIFIER_ON","room":"卫生间1号"}]
    elif text == '书房的风扇，帮我关一下':
        return [{"intent":"FAN_OFF","room":"书房"}]
    elif text == '帮我把主卫的风扇关一下':
        return [{"intent":"FAN_OFF","room":"主卫"}]
    elif text == '把浴室的左帘现在拉开吧':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"浴室"}]
    elif text == '请把浴室的纱帘给打开吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"浴室"}]
    elif text == '麻烦拉上主人房里的窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"主人房"}]
    elif text == '麻烦现在就关客厅的窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"客厅"}]
    elif text == '帮我关掉次卧4号的风扇吧':
        return [{"intent":"FAN_OFF","room":"次卧4号"}]
    elif text == '先帮我把次卧的右帘关一下':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"次卧"}]
    elif text == '帮忙把浴室的除湿机关掉吧':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"浴室"}]
    elif text == '帮我把浴室空净现在开下吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"浴室"}]
    elif text == '琴房的电风扇，帮我开一下':
        return [{"intent":"FAN_ON","room":"琴房"}]
    elif text == '给我先关一下儿童房的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '请帮我把书房的电视关掉。':
        return [{"intent":"TV_OFF","room":"书房"}]
    elif text == '麻烦马上就关主卧的纱帘吧':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '帮我把主卫2窗帘拉开一下呗':
        return [{"intent":"CURTAIN_OPEN","room":"主卫2"}]
    elif text == '主人房那边先打开电动晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"主人房"}]
    elif text == '帮我关闭一下客卧里的加湿器':
        return [{"intent":"HUMIDIFIER_OFF","room":"客卧"}]
    elif text == '把浴室空气净化器开下可以吗':
        return [{"intent":"AIR_PURIFIER_ON","room":"浴室"}]
    elif text == '现在就帮我关闭卫生间开窗器':
        return [{"intent":"WINDOW_CLOSE","room":"卫生间"}]
    elif text == '给我关闭阳台那边的右边窗帘':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"阳台"}]
    elif text == '能不能给我关下书房的加湿器':
        return [{"intent":"HUMIDIFIER_OFF","room":"书房"}]
    elif text == '请帮我启动主人房那边的电视':
        return [{"intent":"TV_ON","room":"主人房"}]
    elif text == '请把浴室空净赶紧关一下好吗':
        return [{"intent":"AIR_PURIFIER_OFF","room":"浴室"}]
    elif text == '请现在就把工作室的布帘关闭':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"工作室"}]
    elif text == '麻烦给我开启厨房空气净化器':
        return [{"intent":"AIR_PURIFIER_ON","room":"厨房"}]
    elif text == 'Set the light brightness to twenty-one%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","value":21}]
    elif text == '卧室的空气净化器给我开启一下':
        return [{"intent":"AIR_PURIFIER_ON","room":"卧室"}]
    elif text == '能不能把儿童房右帘给关闭一下':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '麻烦你把次卧电视机先开开好吗':
        return [{"intent":"TV_ON","room":"次卧"}]
    elif text == '请帮我把工作室的加湿器给关一下':
        return [{"intent":"HUMIDIFIER_OFF","room":"工作室"}]
    elif text == '麻烦你给餐厅开窗器先开一下好吗':
        return [{"intent":"WINDOW_OPEN","room":"餐厅"}]
    elif text == '麻烦帮我这会儿把卧室的窗帘拉开':
        return [{"intent":"CURTAIN_OPEN","room":"卧室"}]
    elif text == 'Open the curtains in the bathroom by 34 percent.':
        return [{"delta":34,"intent":"CURTAIN_SET_DEGREE","room":"bathroom"}]
    elif text == '先把主卫加湿器打开，再把浴室左帘打开':
        return [{"intent":"HUMIDIFIER_ON","room":"主卫"},{"intent":"LEFT_CURTAIN_OPEN","room":"浴室"}]
    elif text == 'Close the curtain in the store room to a 90 degree angle.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"store room","value":90}]
    elif text == 'adjust the curtain in the living room to a 40-degree angle':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":40}]
    elif text == 'Increase the curtain opening by forty-three% in the garage.':
        return [{"delta":43,"intent":"CURTAIN_SET_DEGREE","room":"garage"}]
    elif text == '先打开儿童房1的电视机，再打开同一房间的纱帘':
        return [{"intent":"TV_ON","room":"儿童房1"},{"intent":"SHEER_CURTAIN_OPEN","room":"儿童房1"}]
    elif text == 'Decrease the brightness of the lights to 67 in the guest bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":67}]
    elif text == 'Increase the humidifier intensity to sixty-one in the store room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":61}]
    elif text == 'Lower the aromatherapy device intensity by 25% in the store room.':
        return [{"delta":-25,"intent":"AROMATHERAPY_SET_INTENSITY","room":"store room"}]
    elif text == 'Adjust the intensity of the aromatherapy to 76% in the dining room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"dining room","value":76}]
    elif text == 'Turn off the light and set the fan swing to auto mode in the dining room.':
        return [{"intent":"LIGHT_OFF"},{"intent":"FAN_SET_SWING","room":"dining room","value":"auto"}]
    elif text == 'Decrease the temperature of the heating to 24 degrees in the storage room.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"storage room","value":24}]
    elif text == 'Increase the degree of the curtain in the living room by sixty-nine percent.':
        return [{"delta":69,"intent":"CURTAIN_SET_DEGREE","room":"living room"}]
    elif text == 'decrease the air purifiers fan speed by 1 level to medium in the dining room':
        return [{"delta":-1,"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"dining room"}]
    elif text == 'Adjust the intensity of the aromatherapy device to eighty-three in the kitchen.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"kitchen","value":83}]
    elif text == 'Set the light brightness to 20% in the kitchen and turn off the light in the corridor.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":20},{"intent":"LIGHT_OFF","room":"corridor"}]
    elif text == 'Raise the temperature setting of the air conditioner by eleven degrees in the guest bedroom.':
        return [{"delta":11,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Increase the brightness of the light by 47 percent in the study room and close the garage door.':
        return [{"delta":47,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"GARAGE_DOOR_CLOSE","room":"garage"}]
    elif text == 'Increase the brightness of the light in the kitchen by 36% and close the blinds in the dining room.':
        return [{"delta":36,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"BLINDS_CLOSE","room":"dining room"}]
    elif text == 'Pause the media player in the balcony and increase the curtain degree by 40 percent in the balcony.':
        return [{"intent":"MEDIA_PLAYER_PAUSE","room":"balcony"},{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Increase the intensity of the aromatherapy device by 50% in the foyer, set the curtain to 50 degrees.':
        return [{"delta":50,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"},{"intent":"CURTAIN_SET_DEGREE","value":50}]
    elif text == 'Set the vacuum robot to clean the kitchen area, set the brightness of the light on the balcony to 80.':
        return [{"intent":"ROBOT_VACUUM_SET_CLEANING_AREA","room":"kitchen","value":"kitchen"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":80}]
    elif text == 'Increase the curtain degree by 30% in the study room and set the light brightness in the study room to 17.':
        return [{"delta":30,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":17}]
    elif text == 'Set the fan speed to medium in the living room and set the brightness of the light in the bathroom to 35%.':
        return [{"intent":"FAN_SET_SPEED","room":"living room","value":"medium"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":35}]
    elif text == 'Set the intensity of the dehumidifier to 60, switch the air conditioner in the master bedroom to cool mode.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","value":60},{"intent":"AC_SET_MODE","room":"master bedroom","value":"cool"}]
    elif text == 'Raise the humidifier intensity to 90% in the dining room and turn on the aromatherapy device on the balcony.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":90},{"intent":"AROMATHERAPY_ON","room":"balcony"}]
    elif text == 'Turn off the air purifiers in the master bedroom and lower the brightness of the light in the garage by 90%.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"master bedroom"},{"delta":-90,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == 'Set the heating mode to fan-only in the bathroom and set the brightness of the light in the dining room to 17.':
        return [{"intent":"HEATING_SET_MODE","room":"bathroom","value":"fan only"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":17}]
    elif text == 'Turn off the humidifier in the store room, and set the intensity of the humidifier to 90 in the master bedroom.':
        return [{"intent":"HUMIDIFIER_OFF","room":"store room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":90}]
    elif text == 'Set the brightness of the light in the corridor to 60, set the dehumidifier intensity to 0 in the guest bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":60},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":0}]
    elif text == 'Turn off the lights in the guest bedroom and adjust the heating temperature to 28 degrees in the master bedroom.':
        return [{"intent":"LIGHT_OFF","room":"guest bedroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":28}]
    elif text == 'Increase the curtain in the living room by 40% and decrease the light brightness by 20 percent in the store room.':
        return [{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"delta":-20,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"}]
    elif text == 'Adjust the brightness of the lights to 46 in the living room and set the curtain to 20 degrees in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":46},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":20}]
    elif text == 'Set the brightness of the light to 0 in the bathroom, set the brightness of the light to 30 in the master bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":0},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":30}]
    elif text == 'Decrease the heating temperature in the master bedroom by 13 degrees and take out the trash from the guest bedroom.':
        return [{"delta":-13,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"TRASH_PACK","room":"guest bedroom"}]
    elif text == 'Raise the temperature of the air conditioner by 6 degrees in the study room and open the blinds in the dining room.':
        return [{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"BLINDS_OPEN","room":"dining room"}]
    elif text == 'Turn on the guest bedroom light, and adjust the temperature of the air conditioner to 20 degrees in the study room.':
        return [{"intent":"LIGHT_ON","room":"guest bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":20}]
    elif text == 'Set the fan speed of the air purifiers to low in the dining room, increase the curtain degree by 100% on the balcony.':
        return [{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"dining room","value":"low"},{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Turn off the aromatherapy device on the balcony, adjust the intensity of the aromatherapy in the guest bedroom to 30.':
        return [{"intent":"AROMATHERAPY_OFF","room":"balcony"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":30}]
    elif text == 'Lower the temperature of the heating by 13 degrees in the guest bedroom and turn on the heating in the master bedroom.':
        return [{"delta":-13,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"HEATING_ON","room":"master bedroom"}]
    elif text == 'Set the air conditioner in the study room to cool mode and increase the brightness of the light by 15% in the bathroom.':
        return [{"intent":"AC_SET_MODE","room":"study room","value":"cool"},{"delta":15,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"}]
    elif text == 'Stop the media player in the master bedroom and reduce the intensity of the dehumidifiers in the master bedroom by 28%.':
        return [{"intent":"MEDIA_PLAYER_STOP","room":"master bedroom"},{"delta":-28,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Adjust the air conditioner temperature in the living room to 25 degrees and turn off the humidifier in the master bedroom.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":25},{"intent":"HUMIDIFIER_OFF","room":"master bedroom"}]
    elif text == 'Set the heating temperature to 30 degrees in the living room and set the air conditioner in the guest bedroom to swing up.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":30},{"intent":"AC_SET_SWING","room":"guest bedroom","value":"up"}]
    elif text == 'Decrease the brightness of the light in the bathroom by 75 percent and then turn on the aromatherapy device on the balcony.':
        return [{"delta":-75,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"AROMATHERAPY_ON","room":"balcony"}]
    elif text == 'Set the intensity of the humidifier to 100 in the master bedroom, set the interval of the aromatherapy in the balcony to 40.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":100},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":40}]
    elif text == 'Decrease the brightness of the light in the study room by 83 percent, lower the media player volume by 74% in the living room.':
        return [{"delta":-83,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"delta":-74,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Set the volume of the media player on the balcony to 100 and raise the heating temperature in the master bedroom by 11 degrees.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":100},{"delta":11,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the volume of the media player to 0 on the balcony, decrease the volume of the media player in the living room by 7 percent.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":0},{"delta":-7,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Set the intensity to 20% in the study room for the humidifier and adjust the intensity of the aromatherapy in the living room to 20.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":20},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":20}]
    elif text == 'Increase the intensity of the humidifier by 2% in the guest bedroom, and set the brightness of the light in the master bedroom to 70.':
        return [{"delta":2,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":70}]
    elif text == 'Set the brightness of the light to 50 in the kitchen, and set the temperature of the air conditioner in the study room to 22 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":50},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":22}]
    elif text == 'Adjust the intensity of the dehumidifier in the store room to 30 and increase the heating temperature in the living room by 29 degree.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":30},{"delta":29,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Decrease the brightness of the light in the garage by 34%, set the temperature of the air conditioner in the study room to 16 degrees.':
        return [{"delta":-34,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"intent":"AC_SET_TEMPERATURE","room":"study room","value":16}]
    elif text == 'Set the air purifiers in the dining room to sleep mode and increase the intensity of the aromatherapy device by 52 percent in the foyer.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"dining room","value":"sleep"},{"delta":52,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Set the intensity of the humidifier to 0 in the guest bedroom, and decrease the intensity of the dehumidifier in the dining room by 32%.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":0},{"delta":-32,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Decrease the brightness of the light in the kitchen by 25 percent, increase the intensity of the aromatherapy in the guest bedroom to 60.':
        return [{"delta":-25,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":60}]
    elif text == 'Set the volume of the media player to 20 in the master bedroom, decrease the air conditioner temperature in the living room by 9 degrees.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":20},{"delta":-9,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Set the water heater temperature to 40 degrees in the kitchen and increase the interval of the aromatherapy on the balcony by 21 seconds.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":40},{"delta":21,"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony"}]
    elif text == 'Increase the volume of the media player in the living room by 45 percent and set the curtain position to 10 degrees in the master bedroom.':
        return [{"delta":45,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"intent":"CURTAIN_SET_DEGREE","room":"master bedroom","value":10}]
    elif text == 'Increase the intensity of the humidifier to 40 in the study room and adjust the intensity of the dehumidifiers in the guest bedroom to 80%.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":40},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":80}]
    elif text == 'Increase the brightness of the light in the store room by 49 percent, raise the air conditioner temperature in the guest bedroom by 9 degrees.':
        return [{"delta":49,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"},{"delta":9,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Lower the heating temperature in the living room by 57 degrees and lower the temperature of the air conditioner in the study room by 19 degrees.':
        return [{"delta":-57,"intent":"HEATING_SET_TEMPERATURE","room":"living room"},{"delta":-19,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Adjust the air conditioner temperature in the guest bedroom to 30 degrees and adjust the intensity of the dehumidifiers to 150 in the guest bedroom.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":30},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":150}]
    elif text == 'Reduce the volume of the media player on the balcony by 19 percent and decrease the intensity of the aromatherapy device by 53 percent in the foyer.':
        return [{"delta":-19,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":-53,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Increase the temperature of the air conditioner by 5 degrees in the master bedroom and decrease the intensity of the aromatherapy on the balcony by 50 percent.':
        return [{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":-50,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"}]
    elif text == 'Increase the volume of the media player in the master bedroom by 78 percent and increase the temperature of the air conditioner in the guest bedroom to 29 degrees.':
        return [{"delta":78,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":29}]
    elif text == 'Increase the brightness of the light by 20% in the study room, turn off the dehumidifiers in the living room, and set the temperature of the water heater in the kitchen to 55 degrees.':
        return [{"delta":20,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"},{"intent":"DEHUMIDIFIER_OFF","room":"living room"},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":55}]
    elif text == 'Reduce the brightness of the light in the living room by 42 percent, raise the intensity of the aromatherapy device by 6% in the living room, and set the humidifier to auto mode in the guest bedroom.':
        return [{"delta":-42,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"delta":6,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"},{"intent":"HUMIDIFIER_SET_MODE","room":"guest bedroom","value":"auto"}]
    elif text == 'Set the intensity of the aromatherapy device to 86 in the foyer, set the temperature of the water heater in the kitchen to 75, and increase the intensity of the aromatherapy device by 22% in the guest bedroom.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":86},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":75},{"delta":22,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Turn off the light in the study room, decrease the air conditioner temperature by 12 degrees in the guest bedroom, lower the fan speed in the kitchen by 2 levels, and adjust the light brightness to 100 in the kitchen.':
        return [{"intent":"LIGHT_OFF","room":"study room"},{"delta":-12,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"delta":-2,"intent":"FAN_SET_SPEED","room":"kitchen"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":100}]
    elif text == 'Turn off the lights, set the water heater temperature to 35 degrees in the kitchen, turn on the humidifier in the living room, adjust the brightness of the light to 14 in the corridor, and decrease the brightness of the light in the foyer by 63 percent.':
        return [{"intent":"LIGHT_OFF"},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":35},{"intent":"HUMIDIFIER_ON","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":14},{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Increase the intensity of the humidifier in the master bedroom to 30, raise the volume by 39 percent for the media player in the garage, decrease the brightness of the light in the kitchen by 44 percent, and turn off the aromatherapy device in the corridor.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":30},{"delta":39,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":-44,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"AROMATHERAPY_OFF","room":"corridor"}]
    elif text == 'Lower the brightness of the light in the guest bedroom to 0, set the temperature of the air conditioner to 28 degrees in the guest bedroom, decrease the brightness of the light in the garage by 9 percent, and adjust the brightness of the light in the bathroom to 60.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":0},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":28},{"delta":-9,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":60}]
    elif text == 'Decrease the volume of the media player by 36% on the balcony, set the air conditioner in the master bedroom to cool mode, switch the water heater in the kitchen to heating mode, put the humidifier in the living room into sleep mode, and set the intensity of the dehumidifier in the master bedroom to 30.':
        return [{"delta":-36,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"AC_SET_MODE","room":"master bedroom","value":"cool"},{"intent":"WATER_HEATER_SET_MODE","room":"kitchen","value":"heat"},{"intent":"HUMIDIFIER_SET_MODE","room":"living room","value":"sleep"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":30}]
    elif text == 'Set the humidifier intensity to 40, increase the intensity of the humidifier in the dining room to 70%, set the brightness of the corridor light to 50, turn off the lights in the bathroom, lower the heating temperature in the living room to 21 degrees, and set the degree of the curtain in the study room to 10.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","value":40},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":70},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":50},{"intent":"LIGHT_OFF","room":"bathroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":21},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":10}]
    elif text == 'Take out the trash from the kitchen, change the volume of the media player to 90 in the garage, increase the air conditioner temperature in the master bedroom by 7 degree, decrease the brightness of the store room light by 13%, set the interval for the aromatherapy device in the foyer to 20 minutes, and increase the intensity of the aromatherapy on the balcony to 60.':
        return [{"intent":"TRASH_PACK","room":"kitchen"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":90},{"delta":7,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":-13,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer","value":1200},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":60}]
    return "UNKNOWN"

def rules_0000b(text):
    if text == '3号主人房空调关闭':
        return [{"intent":"AC_OFF","room":"3号主人房"}]
    elif text == '关上客卧的右帘好吗':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '请关上4号主人房布帘':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"4号主人房"}]
    elif text == '请关掉餐厅3的电视机':
        return [{"intent":"TV_OFF","room":"餐厅3"}]
    elif text == '请帮我开儿童房2纱帘':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"儿童房2"}]
    elif text == '麻烦关闭厨房4号空调':
        return [{"intent":"AC_OFF","room":"厨房4号"}]
    elif text == '请把布艺窗帘给打开吧':
        return [{"intent":"CLOTH_CURTAIN_OPEN"}]
    elif text == '把1号厨房的新风机打开':
        return [{"intent":"VENTILATOR_ON","room":"1号厨房"}]
    elif text == '请帮我把办公室2空调开':
        return [{"intent":"AC_ON","room":"办公室2"}]
    elif text == '儿童房电扇先给我关好吗':
        return [{"intent":"FAN_OFF","room":"儿童房"}]
    elif text == '先给我开一开主卫新风机':
        return [{"intent":"VENTILATOR_ON","room":"主卫"}]
    elif text == '帮我打开书斋空气清新机':
        return [{"intent":"AIR_PURIFIER_ON","room":"书斋"}]
    elif text == '把卫生间电视机先给关上':
        return [{"intent":"TV_OFF","room":"卫生间"}]
    elif text == '现在把浴室里电风扇关掉':
        return [{"intent":"FAN_OFF","room":"浴室"}]
    elif text == '给卫生间的加湿器关一下':
        return [{"intent":"HUMIDIFIER_OFF","room":"卫生间"}]
    elif text == '请开下办公室的加湿器吧':
        return [{"intent":"HUMIDIFIER_ON","room":"办公室"}]
    elif text == '请现在就拉上厨房的窗帘':
        return [{"intent":"CURTAIN_CLOSE","room":"厨房"}]
    elif text == '麻烦帮我把客卧布帘关掉':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"客卧"}]
    elif text == '麻烦开厨房3的空气净化器':
        return [{"intent":"AIR_PURIFIER_ON","room":"厨房3"}]
    elif text == '客卧的开窗器给我关闭一下':
        return [{"intent":"WINDOW_CLOSE","room":"客卧"}]
    elif text == '帮我这会儿把餐厅布帘开吧':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"餐厅"}]
    elif text == '给我马上就开一下客厅布帘':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"客厅"}]
    elif text == '请把主卧的晾衣机给放下吧':
        return [{"intent":"DRYING_RACK_DOWN","room":"主卧"}]
    elif text == '赶紧帮我关闭厨房晾衣架吧':
        return [{"intent":"DRYING_RACK_UP","room":"厨房"}]
    elif text == '马上麻烦把工作室除湿机开':
        return [{"intent":"DEHUMIDIFIER_ON","room":"工作室"}]
    elif text == '麻烦你把厨房的窗先关掉吧':
        return [{"intent":"WINDOW_CLOSE","room":"厨房"}]
    elif text == '麻烦把茶室的电风扇关闭吧':
        return [{"intent":"FAN_OFF","room":"茶室"}]
    elif text == '工作室3号的晾衣架升起一下':
        return [{"intent":"DRYING_RACK_UP","room":"工作室3号"}]
    elif text == '请把1号餐厅空气净化器给关':
        return [{"intent":"AIR_PURIFIER_OFF","room":"1号餐厅"}]
    elif text == '帮我把主人房的空调机先开开':
        return [{"intent":"AC_ON","room":"主人房"}]
    elif text == '请帮我把儿童房右帘给拉上。':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '阳台的窗帘，你帮我打开一下':
        return [{"intent":"CURTAIN_OPEN","room":"阳台"}]
    elif text == '餐厅纱帘给我先拉开一下好吗':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"餐厅"}]
    elif text == '请你关闭一下客卫2空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"客卫2"}]
    elif text == '客厅的空调机先给我打开一下吧':
        return [{"intent":"AC_ON","room":"客厅"}]
    elif text == '立刻帮我把主人房的电风扇关闭':
        return [{"intent":"FAN_OFF","room":"主人房"}]
    elif text == '立刻请帮我打开卫生间的新风机':
        return [{"intent":"VENTILATOR_ON","room":"卫生间"}]
    elif text == '请帮我把儿童房新风机开启一下':
        return [{"intent":"VENTILATOR_ON","room":"儿童房"}]
    elif text == '请把书房窗帘赶紧打开一下好吗':
        return [{"intent":"CURTAIN_OPEN","room":"书房"}]
    elif text == 'the curtain in the living room to 90 degrees':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":90}]
    elif text == '帮我把主卫升降晾衣架给我升起吧':
        return [{"intent":"DRYING_RACK_UP","room":"主卫"}]
    elif text == '能不能帮我打开下客卧的开窗器吗':
        return [{"intent":"WINDOW_OPEN","room":"客卧"}]
    elif text == '麻烦你把客厅的净化器给打开一下':
        return [{"intent":"AIR_PURIFIER_ON","room":"客厅"}]
    elif text == 'Raise the curtain in the bathroom by fifty-one%.':
        return [{"delta":51,"intent":"CURTAIN_SET_DEGREE","room":"bathroom"}]
    elif text == '帮我把厨房的加湿器给我开一下好吗':
        return [{"intent":"HUMIDIFIER_ON","room":"厨房"}]
    elif text == '请帮我把工作室里空气净化器打开吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"工作室"}]
    elif text == '麻烦你给书房左边窗帘先开一下好吗':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"书房"}]
    elif text == 'Set the curtain position to 54% in the store room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"store room","value":54}]
    elif text == '把卫生间的升降晾衣架给我升起来好吗':
        return [{"intent":"DRYING_RACK_UP","room":"卫生间"}]
    elif text == 'Raise the bathroom curtain by 60% of its full extent.':
        return [{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"bathroom"}]
    elif text == 'Set the brightness to 10 for the light on the balcony.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":10}]
    elif text == '关闭主卫空气净化器，然后打开厨房加湿器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"主卫"},{"intent":"HUMIDIFIER_ON","room":"厨房"}]
    elif text == 'simply set the heating temperature to 20 in the dining room':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"dining room","value":20}]
    elif text == 'increase the curtain degree by 40 percent on the master bedroom':
        return [{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Lower the temperature of the air conditioner to 32 in the foyer.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"foyer","value":32}]
    elif text == 'Set the intensity of the dehumidifiers to 86% in the study room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":86}]
    elif text == 'Set the intensity of the aromatherapy system to 0 in the balcony.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":0}]
    elif text == 'raise the swing level by 1 in the air conditioner in the dining room':
        return [{"delta":-1,"intent":"AC_SET_SWING","room":"dining room"}]
    elif text == 'Set the water heater temperature to forty-three degrees in the bathroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"bathroom","value":43}]
    elif text == 'Raise the curtain by 30 percent on the balcony and close the garage door.':
        return [{"delta":30,"intent":"CURTAIN_SET_DEGREE","room":"balcony"},{"intent":"GARAGE_DOOR_CLOSE","room":"garage"}]
    elif text == 'Increase the temperature of the heating in the master bedroom by 10 degree.':
        return [{"delta":10,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Adjust the interval of the aromatherapy device to 29 seconds in the bathroom.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"bathroom","value":29}]
    elif text == 'Lower the temperature to twenty-six degrees in the dining room for the heating.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"dining room","value":26}]
    elif text == 'Set the brightness of the light in the foyer to 70, pause the media player in the garage.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":70},{"intent":"MEDIA_PLAYER_PAUSE","room":"garage"}]
    elif text == 'Set the curtain in the study room to 40 degrees and pause the media player in the living room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":40},{"intent":"MEDIA_PLAYER_PAUSE","room":"living room"}]
    elif text == 'Close the curtains in the study room and increase the curtain degree by 40% in the master bedroom.':
        return [{"intent":"CURTAIN_CLOSE","room":"study room"},{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Set the curtain in the living room to 10 degrees and turn off the dehumidifier in the dining room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":10},{"intent":"DEHUMIDIFIER_OFF","room":"dining room"}]
    elif text == 'Stop the vacuum robot and increase the intensity of the aromatherapy device on the balcony to 90%.':
        return [{"intent":"ROBOT_VACUUM_STOP"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":90}]
    elif text == 'Turn on the light in the corridor and set the heating temperature to 27 degrees in the living room.':
        return [{"intent":"LIGHT_ON","room":"corridor"},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":27}]
    elif text == 'Decrease the media player volume in the garage by 59% and turn off the heating in the guest bedroom.':
        return [{"delta":-59,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"intent":"HEATING_OFF","room":"guest bedroom"}]
    elif text == 'Open the blinds in the kitchen, set the air conditioner temperature in the living room to 23 degrees.':
        return [{"intent":"BLINDS_OPEN","room":"kitchen"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":23}]
    elif text == 'Turn off the heating in the guest bedroom and set the heating temperature to 17 in the guest bedroom.':
        return [{"intent":"HEATING_OFF","room":"guest bedroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":17}]
    elif text == 'Lower the fan speed to low in the kitchen and adjust the brightness of the light to 60 on the balcony.':
        return [{"intent":"FAN_SET_SPEED","room":"kitchen","value":"low"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":60}]
    elif text == 'Turn off the lights in the bathroom and set the intensity of dehumidifiers to 70 in the master bedroom.':
        return [{"intent":"LIGHT_OFF","room":"bathroom"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":70}]
    elif text == 'Raise the curtain by 60% in the living room and adjust the brightness of the light in the garage to 60%.':
        return [{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":60}]
    elif text == 'Set the brightness of the light in the study room to 57 and turn on the dehumidifiers in the store room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":57},{"intent":"DEHUMIDIFIER_ON","room":"store room"}]
    elif text == 'Turn off the dehumidifier in the study room and set the brightness of the lights to 46 in the living room.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":46}]
    elif text == 'Turn off the heating in the study room and increase the heating temperature in the bathroom by 26 degrees.':
        return [{"intent":"HEATING_OFF","room":"study room"},{"delta":26,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Set the light brightness to 30% in the living room and set the curtain opening degree to 90 on the balcony.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":30},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":90}]
    elif text == 'Set the fan in the master bedroom to auto swing mode and adjust the light brightness to 80% in the bathroom.':
        return [{"intent":"FAN_SET_SWING","room":"master bedroom","value":"auto"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":80}]
    elif text == 'Turn off the fan in the living room and lower the intensity of the dehumidifiers in the guest bedroom by 69%.':
        return [{"intent":"FAN_OFF","room":"living room"},{"delta":-69,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Turn on the aromatherapy device in the living room, set the dehumidifier intensity to 0 in the guest bedroom.':
        return [{"intent":"AROMATHERAPY_ON","room":"living room"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":0}]
    elif text == 'Set the intensity of aromatherapy to 50 in the foyer and set the brightness to 33 on the light in the bathroom.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":50},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":33}]
    elif text == 'Lower the intensity of the dehumidifier by 97% in the living room and turn off the humidifier in the study room.':
        return [{"delta":-97,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room"},{"intent":"HUMIDIFIER_OFF","room":"study room"}]
    elif text == 'Lower the brightness of the light in the living room to 0 and set the humidifier mode to auto in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":0},{"intent":"HUMIDIFIER_SET_MODE","room":"living room","value":"auto"}]
    elif text == 'Raise the curtains by 100% in the guest bedroom and decrease the intensity of the aromatherapy in the foyer by 60%.':
        return [{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"delta":-60,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"}]
    elif text == 'Set the humidifier in the dining room to auto mode and decrease the volume by 7% for the media player on the balcony.':
        return [{"intent":"HUMIDIFIER_SET_MODE","room":"dining room","value":"auto"},{"delta":-7,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"}]
    elif text == 'Turn off the air purifiers in the garage, decrease the air conditioner temperature by 2 degrees in the master bedroom.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"garage"},{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the air conditioner in the master bedroom to heat mode, and set the aromatherapy interval to 20 in the living room.':
        return [{"intent":"AC_SET_MODE","room":"master bedroom","value":"heat"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room","value":20}]
    elif text == 'Adjust the intensity of the humidifier to 80% in the living room and set the media player volume to 70 in the living room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":80},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":70}]
    elif text == 'Decrease the heating temperature in the study room by 63 degrees, set the brightness of the light in the study room to 40.':
        return [{"delta":-63,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":40}]
    elif text == 'Increase the intensity of the dehumidifiers by 37% in the study room, set the brightness of the light in the garage to 60.':
        return [{"delta":37,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":60}]
    elif text == 'Decrease the intensity of the aromatherapy on the balcony by 34% and switch the humidifier to sleep mode in the study room.':
        return [{"delta":-34,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"},{"intent":"HUMIDIFIER_SET_MODE","room":"study room","value":"sleep"}]
    elif text == 'Raise the curtain degree in the study room by 20% and increase the volume of the media player by 73% in the master bedroom.':
        return [{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"delta":73,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Set the brightness of the light in the garage to 30, decrease the air conditioner temperature in the study room by 5 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":30},{"delta":-5,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Set the heating temperature in the bathroom to 18 degrees, and Set the water heater temperature in the kitchen to 75 degrees.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":18},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":75}]
    elif text == 'Decrease the intensity of the humidifier by 8% in the living room, decrease the brightness of the light in the corridor by 83%.':
        return [{"delta":-8,"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room"},{"delta":-83,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"}]
    elif text == 'Adjust the temperature of the air conditioner in the living room to 21 degrees and turn off the air purifiers in the store room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":21},{"intent":"AIR_PURIFIER_OFF","room":"store room"}]
    elif text == 'Adjust the brightness of the light in the guest bedroom to 0 and increase the fan speed in the guest bedroom by 2 levels to high.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":0},{"intent":"FAN_SET_SPEED","room":"guest bedroom","value":"high"}]
    elif text == 'Set the volume of the media player to 20 in the master bedroom and increase the curtain angle by 20 percent in the master bedroom.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":20},{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Decrease the brightness of the light in the living room by 43 percent, set the heating temperature to 19 degrees in the study room.':
        return [{"delta":-43,"intent":"LIGHT_SET_BRIGHTNESS","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":19}]
    elif text == 'Lower the air conditioner temperature in the living room by 8 degrees, increase the curtain degree by 30 percent in the study room.':
        return [{"delta":-8,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"delta":30,"intent":"CURTAIN_SET_DEGREE","room":"study room"}]
    elif text == 'Increase the curtain coverage by 50% in the guest bedroom and adjust the intensity of the aromatherapy device to 76% on the balcony.':
        return [{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":76}]
    elif text == 'Set the volume of the media player to 70 in the living room, increase the intensity of the aromatherapy in the master bedroom by 90.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":70},{"delta":90,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Increase the brightness of the light to 46% in the store room and raise the degree of the curtain in the master bedroom by 50 percent.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":46},{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Lower the air conditioner temperature in the study room by 7 degrees, and set the intensity of the aromatherapy to 100 on the balcony.':
        return [{"delta":-7,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":100}]
    elif text == 'Set the intensity of the humidifier to 40% in the guest bedroom, decrease the intensity of the dehumidifiers in the study room by 59%.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":40},{"delta":-59,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Decrease the volume of the media player in the garage by 29%, decrease the intensity of the aromatherapy in the corridor by 20 percent.':
        return [{"delta":-29,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":-20,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"}]
    elif text == 'Change the brightness of the light in the dining room to 70 and decrease the brightness of the light in the guest bedroom by 11 percent.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":70},{"delta":-11,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Increase the volume of the media player by 22 percent in the garage and increase the degree of the curtain on the balcony by 90 percent.':
        return [{"delta":22,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Set the brightness of the light in the dining room to 80, set the temperature of the air conditioner in the master bedroom to 30 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":80},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":30}]
    elif text == 'Lower the heating temperature in the guest bedroom by 57 degrees, and increase the volume of the media player by 76% in the master bedroom.':
        return [{"delta":-57,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"delta":76,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Set the temperature of the heating in the guest bedroom to 17 degrees and increase the volume by 1% in the living room for the media player.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":17},{"delta":1,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Decrease the air conditioner temperature in the study room by 8 degrees, increase the intensity of the humidifier in the storage room by 52%.':
        return [{"delta":-8,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"delta":52,"intent":"HUMIDIFIER_SET_INTENSITY"}]
    elif text == 'Increase the swing level of the air conditioner by 1 in the master bedroom and turn the intensity of the dehumidifiers to 30 in the dining room.':
        return [{"delta":1,"intent":"AC_SET_SWING","room":"master bedroom"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":30}]
    elif text == 'Increase the degree of the curtains in the guest bedroom by 50%, adjust the brightness of the light to 35, and turn on the heating in the study room.':
        return [{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","value":35},{"intent":"HEATING_ON","room":"study room"}]
    elif text == 'Decrease the intensity of the dehumidifiers by 30% in the master bedroom, increase the brightness of the light by 16 percent to 30 in the guest bedroom.':
        return [{"delta":-30,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"delta":16,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Change the air conditioner temperature to 30 degrees in the study room and increase the temperature of the air conditioner in the master bedroom by 6 degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":30},{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Increase the interval of the aromatherapy in the guest bedroom by 33 seconds, decrease the temperature of the air conditioner in the living room by 2 degrees.':
        return [{"delta":33,"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom"},{"delta":-2,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Set the dehumidifiers intensity to 60% in the store room, pause the vacuum robot, set the cleaning area for the vacuum robot to the balcony, and increase the curtain in the living room by 80 percent.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":60},{"intent":"ROBOT_VACUUM_PAUSE"},{"intent":"ROBOT_VACUUM_SET_CLEANING_AREA","room":"balcony","value":"balcony"},{"delta":80,"intent":"CURTAIN_SET_DEGREE","room":"living room"}]
    elif text == 'Adjust the temperature of the air conditioner in the guest bedroom to 29 degrees, decrease the brightness of the store room light by 62%, turn on the aromatherapy in the living room, and turn on the light in the store room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":29},{"delta":-62,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"},{"intent":"AROMATHERAPY_ON","room":"living room"},{"intent":"LIGHT_ON","room":"store room"}]
    elif text == 'Turn off the fan in the study room, raise the temperature of the air conditioner by 16 degrees in the master bedroom, decrease the brightness of the light by 40 percent on the balcony, and turn on the light in the store room.':
        return [{"intent":"FAN_OFF","room":"study room"},{"delta":16,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":-40,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"intent":"LIGHT_ON","room":"store room"}]
    elif text == 'Close the curtains in the guest bedroom to 20 degrees, turn off the fan in the living room, set the temperature of the heating system in the guest bedroom to 29, and adjust the brightness of the lights in the master bedroom to 70.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":20},{"intent":"FAN_OFF","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":29},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":70}]
    elif text == 'Turn off the light in the master bedroom, decrease the temperature of the air conditioner in the study room by 12 degrees, set the intensity of the humidifier in the store room to 70%, and set the temperature to 24 on the air conditioner in the guest bedroom.':
        return [{"intent":"LIGHT_OFF","room":"master bedroom"},{"delta":-12,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":70},{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":24}]
    elif text == 'Decrease the brightness of the lights by 30% in the bathroom, set the light brightness to 50 in the garage, close the curtains on the balcony, set the intensity of the dehumidifier to 60 in the master bedroom, and set the temperature of the air conditioner in the living room to 23.':
        return [{"delta":-30,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":50},{"intent":"CURTAIN_CLOSE","room":"balcony"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":60},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":23}]
    elif text == 'Adjust the heating temperature in the study room to 26, close the curtain, increase the intensity of the humidifier to 90 in the study room, increase the speed of the fan in the kitchen by 1 level, adjust the intensity of the aromatherapy in the master bedroom to 70, increase the temperature of the air conditioner by 6 degrees in the study room, and set the volume to 80 in the master bedroom for the media player.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":26},{"intent":"CURTAIN_CLOSE"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":90},{"delta":1,"intent":"FAN_SET_SPEED","room":"kitchen"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":70},{"delta":6,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":80}]
    return "UNKNOWN"

def rules_0000c(text):
    if text == '请先打开主卫晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"主卫"}]
    elif text == '赶紧把餐厅晾衣架开':
        return [{"intent":"DRYING_RACK_DOWN","room":"餐厅"}]
    elif text == '1号餐厅左帘拉开一下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"1号餐厅"}]
    elif text == '3号次卧的电视机打开':
        return [{"intent":"TV_ON","room":"3号次卧"}]
    elif text == '帮我打开餐厅3号窗户':
        return [{"intent":"WINDOW_OPEN","room":"餐厅3号"}]
    elif text == '把新风设备给我开下吧':
        return [{"intent":"VENTILATOR_ON"}]
    elif text == '请先关一关厨房除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"厨房"}]
    elif text == '麻烦你开一下浴室窗户':
        return [{"intent":"WINDOW_OPEN","room":"浴室"}]
    elif text == '麻烦你把餐厅1加湿器关':
        return [{"intent":"HUMIDIFIER_OFF","room":"餐厅1"}]
    elif text == '主卧的布帘帮我关上好吗':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '客卧除湿机现在关上好吗':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"客卧"}]
    elif text == '把餐厅的风扇给关一下吧':
        return [{"intent":"FAN_OFF","room":"餐厅"}]
    elif text == '现在收起3号餐厅的晾衣架':
        return [{"intent":"DRYING_RACK_UP","room":"3号餐厅"}]
    elif text == '请帮我把卫生间3新风机关':
        return [{"intent":"VENTILATOR_OFF","room":"卫生间3"}]
    elif text == '把工作室布帘现在打开好吗':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"工作室"}]
    elif text == '给我把主卧的电扇关一下吧':
        return [{"intent":"FAN_OFF","room":"主卧"}]
    elif text == '赶紧打开一下主卫的除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卫"}]
    elif text == '麻烦立刻关主卫的除湿机吧':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"主卫"}]
    elif text == '麻烦马上把厨房的电视打开':
        return [{"intent":"TV_ON","room":"厨房"}]
    elif text == '先麻烦帮我拉上卫生间的纱帘':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"卫生间"}]
    elif text == '帮我现在就把主卧的风扇关下':
        return [{"intent":"FAN_OFF","room":"主卧"}]
    elif text == '请把浴室的右边窗帘先拉开下':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"浴室"}]
    elif text == '马上麻烦帮我打开浴室除湿机':
        return [{"intent":"DEHUMIDIFIER_ON","room":"浴室"}]
    elif text == '麻烦你把书房的右帘先给打开':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"书房"}]
    elif text == '客卫升降晾衣架先给我放下好吗':
        return [{"intent":"DRYING_RACK_DOWN","room":"客卫"}]
    elif text == '工作室的空气净化器给我关掉吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"工作室"}]
    elif text == '帮我赶紧把办公室的右帘拉开吧':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"办公室"}]
    elif text == '把主人房纱窗帘先给拉开下好吗':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"主人房"}]
    elif text == '请把书房的电扇给我关闭一下吧':
        return [{"intent":"FAN_OFF","room":"书房"}]
    elif text == 'Raise the curtains by 40% in the store room':
        return [{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"store room"}]
    elif text == '办公室除湿器给我先打开一下好吗':
        return [{"intent":"DEHUMIDIFIER_ON","room":"办公室"}]
    elif text == '麻烦你把次卧的新风机给我打开吧':
        return [{"intent":"VENTILATOR_ON","room":"次卧"}]
    elif text == '麻烦你把浴室除湿机给我开开好吗':
        return [{"intent":"DEHUMIDIFIER_ON","room":"浴室"}]
    elif text == '帮我把卧室的空气净化器赶紧关下吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"卧室"}]
    elif text == '请先关闭客卫电视，再关闭主卧风扇':
        return [{"intent":"TV_OFF","room":"客卫"},{"intent":"FAN_OFF","room":"主卧"}]
    elif text == '请把工作室布艺窗帘现在打开一下吧':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"工作室"}]
    elif text == '先把卫生间电视机打开，再把左帘打开':
        return [{"intent":"TV_ON","room":"卫生间"},{"intent":"LEFT_CURTAIN_OPEN"}]
    elif text == '请先打开儿童房左帘，再打开厨房纱帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"儿童房"},{"intent":"SHEER_CURTAIN_OPEN","room":"厨房"}]
    elif text == '关闭卫生间窗帘，然后打开主人房除湿机':
        return [{"intent":"CURTAIN_CLOSE","room":"卫生间"},{"intent":"DEHUMIDIFIER_ON","room":"主人房"}]
    elif text == 'Raise the brightness of the lights in the foyer to 91%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":91}]
    elif text == 'Set the dehumidifier intensity to 43 in the study room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":43}]
    elif text == 'in the master bedroom set the heating temperature to 20':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":20}]
    elif text == 'Adjust the curtain in the foyer to a degree of eighty-six.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"foyer","value":86}]
    elif text == 'Decrease the brightness of the lights by 53% in the kitchen.':
        return [{"delta":-53,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Set the brightness of the light to eighteen% on the balcony.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":18}]
    elif text == 'Adjust the interval of the aromatherapy on the balcony to 60%.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":60}]
    elif text == '帮我打开浴室电风扇，接着打开主卫空气净化器':
        return [{"intent":"FAN_ON","room":"浴室"},{"intent":"AIR_PURIFIER_ON","room":"主卫"}]
    elif text == 'Lower the brightness of the light in the corridor by 71 percent.':
        return [{"delta":-71,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"}]
    elif text == 'Set the water heater temperature to 61 degrees in the study room.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"study room","value":61}]
    elif text == '主人房1的风扇先关闭，接着关闭同一个房间的左帘':
        return [{"intent":"FAN_OFF","room":"主人房1"},{"intent":"LEFT_CURTAIN_CLOSE","room":"主人房1"}]
    elif text == 'Decrease the intensity of the dehumidifier in the dining room by 86%.':
        return [{"delta":-86,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == '先关闭办公室的空调机，再打开同一房间的电动晾衣架':
        return [{"intent":"AC_OFF","room":"办公室"},{"intent":"DRYING_RACK_DOWN","room":"办公室"}]
    elif text == 'Lower the intensity of the aromatherapy in the living room by 39 percent.':
        return [{"delta":-39,"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room"}]
    elif text == 'increase the brightness by 57 percent in the dining room using the lights':
        return [{"delta":57,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"}]
    elif text == 'Increase the intensity of the aromatherapy device by eight% in the kitchen.':
        return [{"delta":8,"intent":"AROMATHERAPY_SET_INTENSITY","room":"kitchen"}]
    elif text == 'Set the temperature to 18 degrees in the store room with the heating system':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"store room","value":18}]
    elif text == 'Adjust the temperature of the water heater to eighty-one degrees in the foyer.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"foyer","value":81}]
    elif text == 'increase the intensity to 100 for the aromatherapy device in the guest bedroom':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":100}]
    elif text == 'Turn off the fan in the dining room, adjust the curtain degree to 30 in the balcony.':
        return [{"intent":"FAN_OFF","room":"dining room"},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":30}]
    elif text == 'Turn on the fan in the master bedroom and increase the curtain on the balcony by 20 percent.':
        return [{"intent":"FAN_ON","room":"master bedroom"},{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Turn on the air purifiers in the living room and raise the curtain in the master bedroom by 80%.':
        return [{"intent":"AIR_PURIFIER_ON","room":"living room"},{"delta":80,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"}]
    elif text == 'Set the speed to high for the fan in the guest bedroom and turn on the heating in the guest bedroom.':
        return [{"intent":"FAN_SET_SPEED","room":"guest bedroom","value":"high"},{"intent":"HEATING_ON","room":"guest bedroom"}]
    elif text == 'Start the vacuum robot and decrease the intensity of the dehumidifiers by 43% in the master bedroom.':
        return [{"intent":"ROBOT_VACUUM_START"},{"delta":-43,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Turn on the air purifiers in the master bedroom and close the curtains on the balcony to 90 degrees.':
        return [{"intent":"AIR_PURIFIER_ON","room":"master bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":90}]
    elif text == 'Set the brightness of the light to 17% in the study room and stop the media player in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":17},{"intent":"MEDIA_PLAYER_STOP","room":"living room"}]
    elif text == 'Increase the media player volume to 20 on the balcony and turn on the air purifiers in the dining room.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":20},{"intent":"AIR_PURIFIER_ON","room":"dining room"}]
    elif text == 'Close the curtain in the guest bedroom completely and set the light brightness to 30 in the living room.':
        return [{"intent":"CURTAIN_CLOSE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":30}]
    elif text == 'Pause the media player in the garage, increase the volume of the media player in the master bedroom by 40%.':
        return [{"intent":"MEDIA_PLAYER_PAUSE","room":"garage"},{"delta":40,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Set the air purifiers mode to auto in the master bedroom and set the curtain degree to 70 in the study room.':
        return [{"intent":"AIR_PURIFIER_SET_MODE","room":"master bedroom","value":"auto"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":70}]
    elif text == 'Increase the brightness of the light in the store room by 17 percent, turn off the aromatherapy in the foyer.':
        return [{"delta":17,"intent":"LIGHT_SET_BRIGHTNESS","room":"store room"},{"intent":"AROMATHERAPY_OFF","room":"foyer"}]
    elif text == 'Turn off the humidifier in the guest bedroom and decrease the brightness of the lights on the balcony by 28%.':
        return [{"intent":"HUMIDIFIER_OFF","room":"guest bedroom"},{"delta":-28,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"}]
    elif text == 'Turn off the humidifier in the master bedroom and adjust the brightness of the light in the store room to 60.':
        return [{"intent":"HUMIDIFIER_OFF","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":60}]
    elif text == 'Increase the heating temperature by 13 degrees in the study room and turn on the aromatherapy in the corridor.':
        return [{"delta":13,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"AROMATHERAPY_ON","room":"corridor"}]
    elif text == 'Set the intensity of the humidifier to 90% in the store room and set the fan to swing down in the dining room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":90},{"intent":"FAN_SET_SWING","room":"dining room","value":"down"}]
    elif text == 'Turn on the heating in the study room, and lower the intensity of the humidifier in the master bedroom by 53%.':
        return [{"intent":"HEATING_ON","room":"study room"},{"delta":-53,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Adjust the brightness of the lights to 35% in the guest bedroom and turn off the humidifier in the dining room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":35},{"intent":"HUMIDIFIER_OFF","room":"dining room"}]
    elif text == 'Set the brightness of the lights in the bathroom to 35 and set the dehumidifier mode to auto in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":35},{"intent":"DEHUMIDIFIER_SET_MODE","room":"living room","value":"auto"}]
    elif text == 'Set the heating temperature in the living room to 23 degrees, set the brightness of the light in the garage to 0.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":23},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":0}]
    elif text == 'Turn off the dehumidifiers in the living room and lower the heating temperature by 64 degrees in the living room.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"living room"},{"delta":-64,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Decrease the brightness of the light on the balcony by 23%, set the brightness of the light in the bathroom to 10.':
        return [{"delta":-23,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":10}]
    elif text == 'Decrease the intensity of the dehumidifiers in the living room by 50 percent and turn off the lights on the balcony.':
        return [{"delta":-50,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room"},{"intent":"LIGHT_OFF","room":"balcony"}]
    elif text == 'Set the heating mode to heat in the study room and adjust the intensity of the dehumidifier in the store room to 80.':
        return [{"intent":"HEATING_SET_MODE","room":"study room","value":"heat"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":80}]
    elif text == 'Increase the intensity of the dehumidifier by 30% in the storeroom, adjust the light intensity in the corridor to 60.':
        return [{"delta":30,"intent":"DEHUMIDIFIER_SET_INTENSITY"},{"intent":"LIGHT_SET_INTENSITY","room":"corridor","value":60}]
    elif text == 'Open the curtains in the guest bedroom by 90% and adjust the intensity of the aromatherapy to 70 in the master bedroom.':
        return [{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":70}]
    elif text == 'Adjust the water heater temperature to 80 degrees in the kitchen, and adjust the light brightness to 40 in the corridor.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":80},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":40}]
    elif text == 'Raise the temperature of the air conditioner in the study room by 28 degrees and open the curtains in the master bedroom.':
        return [{"delta":28,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"CURTAIN_OPEN","room":"master bedroom"}]
    elif text == 'Set the intensity of the aromatherapy in the foyer to 26 and set the heating temperature in the study room to 17 degrees.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":26},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":17}]
    elif text == 'Increase the temperature of the heating in the living room by 3 degree and switch the heating mode to heat in the bathroom.':
        return [{"delta":3,"intent":"HEATING_SET_TEMPERATURE","room":"living room"},{"intent":"HEATING_SET_MODE","room":"bathroom","value":"heat"}]
    elif text == 'Decrease the volume of the media player on the balcony by 6 percent, and increase the curtain degree by 50% in the living room.':
        return [{"delta":-6,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"living room"}]
    elif text == 'Set the temperature of the heating to 30 in the bathroom and increase the volume of the media player by 81 percent in the garage.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":30},{"delta":81,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Change the intensity of the dehumidifier in the store room to 30 and adjust the brightness of the lights in the master bedroom to 0.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":30},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":0}]
    elif text == 'Turn off the dehumidifier in the master bedroom, and set the temperature of the air conditioner in the master bedroom to 20 degrees.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"master bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":20}]
    elif text == 'Increase the degree of the curtain in the study room by 20 percent and set the heating temperature to 16 degrees in the master bedroom.':
        return [{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":16}]
    elif text == 'Adjust the intensity of the dehumidifier in the study room to 70% and adjust the temperature of the water heater in the kitchen to 60 degrees.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":70},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":60}]
    elif text == 'Adjust the volume to 150 on the media player in the garage and set the temperature of the air conditioner in the master bedroom to 17 degrees.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":150},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":17}]
    elif text == 'Increase the temperature of the air conditioner in the master bedroom by 12 degree and set the brightness to 80 for the light in the store room.':
        return [{"delta":12,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":80}]
    elif text == 'Set the fan speed of the air purifiers to medium in the study room, and increase the air conditioner temperature by 5 degrees in the guest bedroom.':
        return [{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"study room","value":"medium"},{"delta":5,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Raise the air conditioner temperature in the master bedroom by 16 degrees, set the brightness of the light to 14% in the bathroom, increase the volume of the media player by 77% in the living room, and set the heating temperature to 25 in the living room.':
        return [{"delta":16,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":14},{"delta":77,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"living room","value":25}]
    elif text == 'Adjust the dehumidifiers intensity to 10% in the guest bedroom, lower the air conditioner temperature in the study room by 7 degree, reduce the heating temperature in the bathroom by 3 degrees, and adjust the curtain angle to 30 degrees in the living room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":10},{"delta":-7,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"delta":-3,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":30}]
    elif text == 'Adjust the temperature of the air conditioner in the study room to 21 degrees, decrease the brightness of the light by 9% in the dining room, increase the intensity of the dehumidifiers in the dining room to 30, and switch the air purifiers mode to sleep in the store room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"study room","value":21},{"delta":-9,"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"dining room","value":30},{"intent":"AIR_PURIFIER_SET_MODE","room":"store room","value":"sleep"}]
    elif text == 'Turn on the store room light, increase the brightness of the light by 61% in the garage, decrease the intensity of the humidifier by 43% in the study room, lower the heating temperature in the study room to 28 degrees, set the degree of the curtain to 100 in the guest bedroom, set the brightness to 10% for the light in the foyer, and increase the intensity of the aromatherapy on the balcony by 69%.':
        return [{"intent":"LIGHT_ON","room":"store room"},{"delta":61,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"delta":-43,"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room"},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":28},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":100},{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":10},{"delta":69,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"}]
    return "UNKNOWN"

def rules_0000d(text):
    if text == '开卧室4号的窗户':
        return [{"intent":"WINDOW_OPEN","room":"卧室4号"}]
    elif text == '电风扇给我先打开':
        return [{"intent":"FAN_ON"}]
    elif text == '1号次卧除湿机打开':
        return [{"intent":"DEHUMIDIFIER_ON","room":"1号次卧"}]
    elif text == '厨房风扇帮我关闭好吗':
        return [{"intent":"FAN_OFF","room":"厨房"}]
    elif text == '现在主卧开窗器开一下':
        return [{"intent":"WINDOW_OPEN","room":"主卧"}]
    elif text == '现在降下客卫3的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"客卫3"}]
    elif text == 'Adjust the curtain to 58 degrees.':
        return [{"intent":"CURTAIN_SET_DEGREE","value":58}]
    elif text == '降下一下办公室的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"办公室"}]
    elif text == '可以把浴室1的电视机关吗':
        return [{"intent":"TV_OFF","room":"浴室1"}]
    elif text == '请你把4号卫生间晾衣架开':
        return [{"intent":"DRYING_RACK_DOWN","room":"4号卫生间"}]
    elif text == '现在就把主卫的加湿器关吧':
        return [{"intent":"HUMIDIFIER_OFF","room":"主卫"}]
    elif text == '给我收起厨房那边的晾衣架':
        return [{"intent":"DRYING_RACK_UP","room":"厨房"}]
    elif text == '给我现在关一下主卫开窗器':
        return [{"intent":"WINDOW_CLOSE","room":"主卫"}]
    elif text == '给我现在就开客卫的加湿器':
        return [{"intent":"HUMIDIFIER_ON","room":"客卫"}]
    elif text == '请把客卫纱帘先拉开一下吧':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卫"}]
    elif text == '马上麻烦关卫生间电风扇吧':
        return [{"intent":"FAN_OFF","room":"卫生间"}]
    elif text == '麻烦这会儿开办公室电风扇':
        return [{"intent":"FAN_ON","room":"办公室"}]
    elif text == '把儿童房的新风设备给我关了':
        return [{"intent":"VENTILATOR_OFF","room":"儿童房"}]
    elif text == '请放下一下客卫那边晾衣架。':
        return [{"intent":"DRYING_RACK_DOWN","room":"客卫"}]
    elif text == '这会儿帮我开一下客卧新风机':
        return [{"intent":"VENTILATOR_ON","room":"客卧"}]
    elif text == '麻烦把厨房的窗帘给打开下吧':
        return [{"intent":"CURTAIN_OPEN","room":"厨房"}]
    elif text == '工作室这间的空气清新机关一下':
        return [{"intent":"AIR_PURIFIER_OFF","room":"工作室"}]
    elif text == '帮我把客卫那边的除湿机打开。':
        return [{"intent":"DEHUMIDIFIER_ON","room":"客卫"}]
    elif text == '能不能帮我把餐厅空调关一关吗':
        return [{"intent":"AC_OFF","room":"餐厅"}]
    elif text == '能不能给我把卧室左帘给关一下':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"卧室"}]
    elif text == '麻烦你给次卧新风机先打开好吗':
        return [{"intent":"VENTILATOR_ON","room":"次卧"}]
    elif text == '现在就麻烦把卫生间空调关闭一下':
        return [{"intent":"AC_OFF","room":"卫生间"}]
    elif text == '立刻麻烦关一下主人房空气净化器':
        return [{"intent":"AIR_PURIFIER_OFF","room":"主人房"}]
    elif text == '麻烦你把卧室的加湿机给打开好吗':
        return [{"intent":"HUMIDIFIER_ON","room":"卧室"}]
    elif text == '麻烦你把客卧的加湿器现在打开吧':
        return [{"intent":"HUMIDIFIER_ON","room":"客卧"}]
    elif text == 'adjust the living room media player volume to 0':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":0}]
    elif text == '先打开客卫加湿器再关闭主卫电风扇':
        return [{"intent":"HUMIDIFIER_ON","room":"客卫"},{"intent":"FAN_OFF","room":"主卫"}]
    elif text == 'Set the curtain degree in the guest bedroom to 96.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":96}]
    elif text == 'Raise the curtains in the storage room by 63 percent.':
        return [{"delta":63,"intent":"CURTAIN_SET_DEGREE","room":"storage room"}]
    elif text == 'Adjust the dehumidifier intensity to 46 in the garage.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"garage","value":46}]
    elif text == 'Set the intensity to 85 on the humidifier in the kitchen.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"kitchen","value":85}]
    elif text == 'Increase the curtain degree on the dining room by 50 percent.':
        return [{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"dining room"}]
    elif text == 'adjust the aromatherapy intensity on the guest bedroom to 20%':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":20}]
    elif text == 'Adjust the aromatherapy interval to 4 minutes in the bathroom.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"bathroom","value":240}]
    elif text == 'Adjust the temperature of the heating to 22 in the study room.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":22}]
    elif text == 'adjust the intensity of the aromatherapy on the balcony to 20%':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":20}]
    elif text == 'Change the aromatherapy interval to 40 seconds in the study room.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"study room","value":40}]
    elif text == 'Adjust the temperature of the heating to twenty-four in the bathroom.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":24}]
    elif text == 'increase the volume by 1 percent for the media player in the corridor':
        return [{"delta":1,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"corridor"}]
    elif text == 'Change the brightness of the light in the master bedroom to 93 percent.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":93}]
    elif text == 'Lower the intensity of the dehumidifier by 99 percent in the living room.':
        return [{"delta":-99,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room"}]
    elif text == 'Increase the intensity of the dehumidifiers by 52 percent in the bathroom.':
        return [{"delta":52,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"bathroom"}]
    elif text == 'Adjust the interval of the aromatherapy device in the garage to twenty-eight seconds.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"garage","value":28}]
    elif text == 'Adjust the brightness of the light to 57, and set the curtain to 90 degrees on the balcony.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","value":57},{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":90}]
    elif text == 'Turn on the air purifiers in the study room and set the curtain degree to 30% in the study room.':
        return [{"intent":"AIR_PURIFIER_ON","room":"study room"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":30}]
    elif text == 'Close the curtains in the master bedroom and set the brightness of the light on the balcony to 30.':
        return [{"intent":"CURTAIN_CLOSE","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":30}]
    elif text == 'Turn off the dehumidifiers in the dining room and set the fan in the guest bedroom to middle swing.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"dining room"},{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"middle"}]
    elif text == 'Turn on the dehumidifiers and adjust the temperature of the heating in the master bedroom to 19 degrees.':
        return [{"intent":"DEHUMIDIFIER_ON"},{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":19}]
    elif text == 'Reduce the brightness of the light in the guest bedroom by 16% and turn off the heating in the living room.':
        return [{"delta":-16,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"},{"intent":"HEATING_OFF","room":"living room"}]
    elif text == 'Turn off the air purifiers in the garage, decrease the brightness of the light in the corridor by 4 percent.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"garage"},{"delta":-4,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"}]
    elif text == 'Decrease the intensity of the humidifier in the store room by 48%, and turn on the aromatherapy in the foyer.':
        return [{"delta":-48,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"},{"intent":"AROMATHERAPY_ON","room":"foyer"}]
    elif text == 'Turn on the heating in the living room and decrease the air conditioner temperature to 20 in the living room.':
        return [{"intent":"HEATING_ON","room":"living room"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":20}]
    elif text == 'Turn on the aromatherapy in the foyer and increase the intensity of the dehumidifier by 30% in the store room.':
        return [{"intent":"AROMATHERAPY_ON","room":"foyer"},{"delta":30,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Close the curtains on the balcony and increase the brightness of the lights in the guest bedroom by 71 percent.':
        return [{"intent":"CURTAIN_CLOSE","room":"balcony"},{"delta":71,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Turn off the dehumidifier in the dining room and increase the brightness of the light in the study room by 72%.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"dining room"},{"delta":72,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"}]
    elif text == 'Adjust the brightness of the light on the balcony to 10% and adjust the curtain in the living room to 50 degree.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":10},{"intent":"CURTAIN_SET_DEGREE","room":"living room","value":50}]
    elif text == 'Adjust the temperature of the heating in the bathroom to 25 degrees and then turn off the fan in the study room.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":25},{"intent":"FAN_OFF","room":"study room"}]
    elif text == 'Increase the brightness of the light by 44 percent in the garage and turn off the dehumidifier in the store room.':
        return [{"delta":44,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"intent":"DEHUMIDIFIER_OFF","room":"store room"}]
    elif text == 'Dim the lights in the foyer by 36% and decrease the interval of the aromatherapy device in the corridor by 4 seconds.':
        return [{"delta":-36,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"delta":-4,"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor"}]
    elif text == 'Turn on the air conditioner in the living room, and increase the brightness of the light in the guest bedroom by 80%.':
        return [{"intent":"AC_ON","room":"living room"},{"delta":80,"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom"}]
    elif text == 'Increase the volume of the media player in the garage to 90 and turn on the aromatherapy device in the master bedroom.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":90},{"intent":"AROMATHERAPY_ON","room":"master bedroom"}]
    elif text == 'Set the water heater temperature to 80 in the kitchen and adjust the aromatherapy interval to 60 seconds in the foyer.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":80},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer","value":60}]
    elif text == 'Set the dehumidifiers in the master bedroom to sleep mode, set the intensity of the aromatherapy in the corridor to 40.':
        return [{"intent":"DEHUMIDIFIER_SET_MODE","room":"master bedroom","value":"sleep"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":40}]
    elif text == 'Decrease the brightness of the light in the foyer by 53%, and set the brightness of the light to 100 in the dining room.':
        return [{"delta":-53,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"dining room","value":100}]
    elif text == 'Set the volume of the media player to 70 in the living room, set the fan speed to auto for the fan in the master bedroom.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":70},{"intent":"FAN_SET_SPEED","room":"master bedroom","value":"auto"}]
    elif text == 'Decrease the intensity of the aromatherapy in the corridor by 64%, set the heating in the master bedroom to fan only mode.':
        return [{"delta":-64,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"},{"intent":"HEATING_SET_MODE","room":"master bedroom","value":"fan only"}]
    elif text == 'Adjust the brightness of the light to 80 in the living room and set the intensity of the humidifier in the store room to 80%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":80},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":80}]
    elif text == 'Set the intensity of the aromatherapy to 100 in the living room and lower the volume of the media player by 70% in the garage.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":100},{"delta":-70,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the volume of the media player to 50 in the living room, and decrease the volume of the media player by 50% in the garage.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":50},{"delta":-50,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Set the brightness of the light to 100 in the master bedroom, set the temperature of the heating in the bathroom to 18 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":100},{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":18}]
    elif text == 'Set the intensity of the aromatherapy device to 40 in the guest bedroom, and increase the curtain degree by 80% on the balcony.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":40},{"delta":80,"intent":"CURTAIN_SET_DEGREE","room":"balcony"}]
    elif text == 'Set the intensity of the humidifier to 90 in the study room, set the air conditioner temperature in the living room to 25 degrees.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":90},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":25}]
    elif text == 'Increase the volume of the media player in the master bedroom by 24 percent and increase the fan speed in the living room by 1 level.':
        return [{"delta":24,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"delta":1,"intent":"FAN_SET_SPEED","room":"living room"}]
    elif text == 'Set the air conditioner temperature in the living room to 20 degrees, set the heating temperature in the guest bedroom to 30 degrees.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":20},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":30}]
    elif text == 'Set the media player volume to 10% in the master bedroom and set the intensity of the aromatherapy device in the master bedroom to 26.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":10},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":26}]
    elif text == 'Increase the intensity of the humidifier by 30% in the guest bedroom, increase the intensity of the aromatherapy in the balcony by 30%.':
        return [{"delta":30,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"delta":30,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"}]
    elif text == 'Set the water heater temperature to 30 degrees in the kitchen and set the temperature to 22 for the air conditioner in the living room.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":30},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":22}]
    elif text == 'Adjust the brightness of the light to 46% in the store room and adjust the air conditioner temperature in the living room to 18 degrees.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":46},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":18}]
    elif text == 'Set the water heater temperature in the kitchen to 95 degrees, decrease the volume of the media player in the living room by 30 percent.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":95},{"delta":-30,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"}]
    elif text == 'Adjust the temperature of the heating system in the master bedroom to 24 degrees, and set the brightness of the light on the balcony to 17.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":24},{"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony","value":17}]
    elif text == 'Increase the heating temperature in the study room by 6 degrees and adjust the intensity of the aromatherapy device to 20 in the living room.':
        return [{"delta":6,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":20}]
    elif text == 'Start the vacuum robot in the designated room, set the curtains to 90 degrees in the guest bedroom, and set the brightness of the lights to 33 in the master bedroom.':
        return [{"intent":"ROBOT_VACUUM_START"},{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":90},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":33}]
    elif text == 'Increase the temperature of the heating in the master bedroom by 1 degree, turn off the light in the guest bedroom, and lower the heating temperature by 10 degrees in the study room.':
        return [{"delta":1,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"intent":"LIGHT_OFF","room":"guest bedroom"},{"delta":-10,"intent":"HEATING_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Increase the volume by 79% on the media player in the master bedroom, set the intensity of the aromatherapy to 90 in the master bedroom, and decrease the heating temperature in the living room by 59 degrees.':
        return [{"delta":79,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":90},{"delta":-59,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Set the aromatherapy intensity to 30 in the master bedroom, increase the temperature of the air conditioner in the master bedroom by 30 degree, and increase the volume of the media player in the garage by 44%.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":30},{"delta":30,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":44,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Decrease the brightness of the light by 41% in the master bedroom, adjust the air conditioner temperature in the living room to 21 degrees, adjust the dehumidifiers intensity to 70% in the master bedroom, and turn off the humidifier in the living room.':
        return [{"delta":-41,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":21},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":70},{"intent":"HUMIDIFIER_OFF","room":"living room"}]
    elif text == 'Decrease the temperature by 2 degrees for the heating in the living room, turn off the lights in the master bedroom, increase the intensity of the aromatherapy by 69% in the corridor, and set the intensity of the humidifier in the guest bedroom to 70%.':
        return [{"delta":-2,"intent":"HEATING_SET_TEMPERATURE","room":"living room"},{"intent":"LIGHT_OFF","room":"master bedroom"},{"delta":69,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":70}]
    elif text == 'Increase the intensity of the humidifier in the study room to 10, turn on the humidifier in the store room, decrease the intensity of the dehumidifiers by 30 percent in the master bedroom, and raise the intensity of the dehumidifiers by 76% in the store room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":10},{"intent":"HUMIDIFIER_ON","room":"store room"},{"delta":-30,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"delta":76,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Lower the air conditioner temperature by 10 degrees in the living room, set the aromatherapy intensity to 74% in the master bedroom, adjust the fan swing to the middle in the guest bedroom, increase the dehumidifier intensity by 75% in the study room, raise the temperature of the heating in the master bedroom by 4 degrees, and increase the air conditioner temperature in the master bedroom by 16 degree.':
        return [{"delta":-10,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":74},{"intent":"FAN_SET_SWING","room":"guest bedroom","value":"middle"},{"delta":75,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"},{"delta":4,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"},{"delta":16,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Decrease the light brightness by 80 percent in the kitchen, adjust the humidifier intensity in the guest bedroom to 10%, set the intensity of the aromatherapy device to 30% on the balcony, set the water heater temperature to 45 in the kitchen, increase the intensity of the aromatherapy in the master bedroom by 96, set the interval of the aromatherapy device to 10 in the guest bedroom, and adjust the air conditioner temperature in the living room to 80 degrees.':
        return [{"delta":-80,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":10},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":30},{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":45},{"delta":96,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom","value":10},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":80}]
    return "UNKNOWN"

def rules_0000e(text):
    if text == '开客厅3的新风机':
        return [{"intent":"VENTILATOR_ON","room":"客厅3"}]
    elif text == '客卧电扇先开下吧':
        return [{"intent":"FAN_ON","room":"客卧"}]
    elif text == '把纱帘给关上好吗':
        return [{"intent":"SHEER_CURTAIN_CLOSE"}]
    elif text == '把次卧3晾衣架收起':
        return [{"intent":"DRYING_RACK_UP","room":"次卧3"}]
    elif text == '立刻把主卫窗帘开吧':
        return [{"intent":"CURTAIN_OPEN","room":"主卫"}]
    elif text == '把卧室晾衣架给关闭呗':
        return [{"intent":"DRYING_RACK_UP","room":"卧室"}]
    elif text == '给卧室开窗器先开一下':
        return [{"intent":"WINDOW_OPEN","room":"卧室"}]
    elif text == '请你开工作室的电视机':
        return [{"intent":"TV_ON","room":"工作室"}]
    elif text == '请把加湿器先给关上吧':
        return [{"intent":"HUMIDIFIER_OFF"}]
    elif text == '请你把书房3号左帘关上':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"书房3号"}]
    elif text == '先麻烦把主人房纱帘拉开':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"主人房"}]
    elif text == '卫生间电视机先给我开吧':
        return [{"intent":"TV_ON","room":"卫生间"}]
    elif text == '帮忙把卧室除湿机给关闭':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"卧室"}]
    elif text == '把主卧除湿机先给关下吧':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"主卧"}]
    elif text == '把浴室左帘给关闭一下吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"浴室"}]
    elif text == '立刻帮我关一下卧室电视':
        return [{"intent":"TV_OFF","room":"卧室"}]
    elif text == '给我把儿童房电视关闭吧':
        return [{"intent":"TV_OFF","room":"儿童房"}]
    elif text == '请马上就把主人房布帘开':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"主人房"}]
    elif text == '帮我拉开儿童房5这幅窗帘':
        return [{"intent":"CURTAIN_OPEN","room":"儿童房5"}]
    elif text == '请帮我开1号次卧加湿器吧':
        return [{"intent":"HUMIDIFIER_ON","room":"1号次卧"}]
    elif text == '请帮我开客卫4号电风扇吧':
        return [{"intent":"FAN_ON","room":"客卫4号"}]
    elif text == '麻烦你关2号次卧的电风扇':
        return [{"intent":"FAN_OFF","room":"2号次卧"}]
    elif text == '先帮我关闭浴室的电风扇吧':
        return [{"intent":"FAN_OFF","room":"浴室"}]
    elif text == '先麻烦开一下工作室晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"工作室"}]
    elif text == '帮我拉开客卧那边的纱帘。':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客卧"}]
    elif text == '把餐厅的电风扇赶紧打开吧':
        return [{"intent":"FAN_ON","room":"餐厅"}]
    elif text == '请把加湿机赶紧关闭一下吧':
        return [{"intent":"HUMIDIFIER_OFF"}]
    elif text == '马上帮我开下办公室的电视':
        return [{"intent":"TV_ON","room":"办公室"}]
    elif text == '请你把主人房1加湿器开一下':
        return [{"intent":"HUMIDIFIER_ON","room":"主人房1"}]
    elif text == '主卧的左边窗帘现在关闭好吗':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '帮我这会儿把主卧的左帘关吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"主卧"}]
    elif text == '请先把儿童房左帘给拉开一下':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"儿童房"}]
    elif text == '请马上打开一下工作室的布帘':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"工作室"}]
    elif text == '这会儿帮我打开主卫除湿机吧':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卫"}]
    elif text == '麻烦帮我关一下书房的空调吧':
        return [{"intent":"AC_OFF","room":"书房"}]
    elif text == '麻烦打开洗衣房右帘，谢谢。':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"洗衣房"}]
    elif text == '麻烦拉开书房那幅左边窗帘吧':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"书房"}]
    elif text == '帮我打开一下3号浴室的新风机':
        return [{"intent":"VENTILATOR_ON","room":"3号浴室"}]
    elif text == '帮我把儿童房4号的新风机开吧':
        return [{"intent":"VENTILATOR_ON","room":"儿童房4号"}]
    elif text == '请你把2号次卧的新风机开一下':
        return [{"intent":"VENTILATOR_ON","room":"2号次卧"}]
    elif text == '麻烦把次卧2号的新风机开一下':
        return [{"intent":"VENTILATOR_ON","room":"次卧2号"}]
    elif text == '帮我赶紧把儿童房右帘关闭一下':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '现在就关闭客用卫生间的晾衣架':
        return [{"intent":"DRYING_RACK_UP","room":"客用卫生间"}]
    elif text == '给我马上就拉开一下客厅的右帘':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"客厅"}]
    elif text == '请帮我打开一下卧室那边风扇。':
        return [{"intent":"FAN_ON","room":"卧室"}]
    elif text == '马上就麻烦把客厅的纱帘开一下':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"客厅"}]
    elif text == '麻烦你把儿童房那边左帘拉上。':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"儿童房"}]
    elif text == '麻烦你把次卧纱帘赶紧打开一下':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"次卧"}]
    elif text == '请帮我把1号次卧的加湿器开一下':
        return [{"intent":"HUMIDIFIER_ON","room":"1号次卧"}]
    elif text == '把浴室空气净化机先关闭一下好吗':
        return [{"intent":"AIR_PURIFIER_OFF","room":"浴室"}]
    elif text == '请把卫生间右侧窗帘赶紧打开好吗':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"卫生间"}]
    elif text == '请帮我把主人房那边的布帘关上一下':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"主人房"}]
    elif text == '麻烦你把卧室的电扇给我关一下好吗':
        return [{"intent":"FAN_OFF","room":"卧室"}]
    elif text == '现在就请帮我把卫生间的布帘拉开一下':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"卫生间"}]
    elif text == '请马上就帮忙开一下客卫的空气净化器':
        return [{"intent":"AIR_PURIFIER_ON","room":"客卫"}]
    elif text == '麻烦你把卧室加湿器先给关闭一下好吗':
        return [{"intent":"HUMIDIFIER_OFF","room":"卧室"}]
    elif text == '麻烦你把次卧的右边窗帘先给打开一下吧':
        return [{"intent":"RIGHT_CURTAIN_OPEN","room":"次卧"}]
    elif text == 'Adjust the intensity of the dehumidifiers to 22 in the kitchen.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"kitchen","value":22}]
    elif text == 'Increase the aromatherapy intensity to three in the store room.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"store room","value":3}]
    elif text == 'Set the fan speed of the air purifiers in the dining room to low':
        return [{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"dining room","value":"low"}]
    elif text == 'increase the brightness of the lights on the garage by 29 percent':
        return [{"delta":29,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == '客卧的风扇先打开，接着关闭同一个房间的除湿机':
        return [{"intent":"FAN_ON","room":"客卧"},{"intent":"DEHUMIDIFIER_OFF","room":"客卧"}]
    elif text == 'Adjust the interval of the aromatherapy to 8 minutes in the kitchen.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"kitchen","value":480}]
    elif text == 'Decrease the air conditioner temperature to 22 in the guest bedroom.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"guest bedroom","value":22}]
    elif text == 'Decrease the interval by eighteen seconds for the aromatherapy device.':
        return [{"delta":-18,"intent":"AROMATHERAPY_SET_INTERVAL"}]
    elif text == 'increase the curtain opening degree by 60 percent in the guest bedroom':
        return [{"delta":60,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Set the aromatherapy device in the corridor to an interval of 40 minutes.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor","value":2400}]
    elif text == 'Set the interval of the aromatherapy device in the study room to 44 minutes.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"study room","value":2640}]
    elif text == 'Adjust the temperature to seventeen degrees on the air conditioner in the garage.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"garage","value":17}]
    elif text == 'Adjust the intensity of the aromatherapy in the guest bedroom by increasing it by 1%':
        return [{"delta":1,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Open the blinds in the bathroom and set the brightness of the study room light to 30%.':
        return [{"intent":"BLINDS_OPEN","room":"bathroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":30}]
    elif text == 'Set the heating temperature in the master bedroom to 18 degrees, pause the vacuum robot.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":18},{"intent":"ROBOT_VACUUM_PAUSE"}]
    elif text == 'Turn on the aromatherapy, and increase the intensity of the curtain by 20% in the guest bedroom.':
        return [{"intent":"AROMATHERAPY_ON"},{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"}]
    elif text == 'Increase the brightness of the light by 72 percent in the master bedroom and turn off the lights.':
        return [{"delta":72,"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom"},{"intent":"LIGHT_OFF"}]
    elif text == 'Set the heating in the bathroom to fan only mode, set the aromatherapy interval to 30 in the foyer.':
        return [{"intent":"HEATING_SET_MODE","room":"bathroom","value":"fan only"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer","value":30}]
    elif text == 'Turn on the fan in the study room, increase the brightness of the light in the kitchen by 50 percent.':
        return [{"intent":"FAN_ON","room":"study room"},{"delta":50,"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen"}]
    elif text == 'Set the brightness of the light in the store room to 90, increase the intensity of the humidifier by 75%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":90},{"delta":75,"intent":"HUMIDIFIER_SET_INTENSITY"}]
    elif text == 'Turn off the lights in the garage and increase the volume of the media player by 72% in the master bedroom.':
        return [{"intent":"LIGHT_OFF","room":"garage"},{"delta":72,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Increase the brightness of the light by 29 percent in the corridor and stop the media player in the living room.':
        return [{"delta":29,"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor"},{"intent":"MEDIA_PLAYER_STOP","room":"living room"}]
    elif text == 'Set the brightness of the light to 70 in the living room, raise the brightness of the light in the garage by 55%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":70},{"delta":55,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == 'Decrease the brightness of the light in the garage by 63%, set the brightness of the light in the study room to 60.':
        return [{"delta":-63,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":60}]
    elif text == 'Set the brightness of the light to 90 in the master bedroom, set the air purifiers in the dining room to auto mode.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":90},{"intent":"AIR_PURIFIER_SET_MODE","room":"dining room","value":"auto"}]
    elif text == 'Set the humidifier in the guest bedroom to sleep mode and change the brightness of the light in the bathroom to 14.':
        return [{"intent":"HUMIDIFIER_SET_MODE","room":"guest bedroom","value":"sleep"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":14}]
    elif text == 'Set the intensity of the dehumidifier to 50 in the store room, set the brightness of the light in the foyer to 100.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":50},{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":100}]
    elif text == 'Turn off the light in the dining room and reduce the air conditioner temperature in the guest bedroom by 21 degrees.':
        return [{"intent":"LIGHT_OFF","room":"dining room"},{"delta":-21,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Decrease the volume by 80% in the garage for the media player and turn off the air conditioner in the master bedroom.':
        return [{"delta":-80,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"intent":"AC_OFF","room":"master bedroom"}]
    elif text == 'Turn off the dehumidifier in the master bedroom and increase the intensity of the humidifier to 50% in the study room.':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"master bedroom"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":50}]
    elif text == 'Adjust the air conditioner temperature in the living room to 29 degrees and set the brightness to 20 in the foyer light.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":29},{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":20}]
    elif text == 'Increase the intensity of the aromatherapy in the corridor by 69% and adjust the light brightness to 20 in the corridor.':
        return [{"delta":69,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"corridor","value":20}]
    elif text == 'Set the curtain angle to 60 degrees in the guest bedroom and decrease the aromatherapy intensity by 65% in the corridor.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":60},{"delta":-65,"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor"}]
    elif text == 'Turn off the air purifiers in the garage and decrease the intensity of the humidifier by 79 percent in the master bedroom.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"garage"},{"delta":-79,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Increase the aromatherapy intensity by 24% on the balcony and set the air conditioner in the master bedroom to fan-only mode.':
        return [{"delta":24,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"},{"intent":"AC_SET_MODE","room":"master bedroom","value":"fan only"}]
    elif text == 'Set the interval of the aromatherapy in the corridor to 30 minutes, set the intensity of the aromatherapy in the foyer to 60.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"corridor","value":1800},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":60}]
    elif text == 'Stop the media player in the living room and then increase the temperature of the heating in the guest bedroom to 30 degrees.':
        return [{"intent":"MEDIA_PLAYER_STOP","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":30}]
    elif text == 'Increase the curtain degree by 40 percent in the living room and decrease the heating temperature in the bathroom to 24 degrees.':
        return [{"delta":40,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"bathroom","value":24}]
    elif text == 'Increase the light brightness by 77% in the bathroom and set the air conditioner temperature to 21 degrees in the master bedroom.':
        return [{"delta":77,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":21}]
    elif text == 'Close the curtains in the master bedroom halfway and lower the temperature of the air conditioner in the study room by 24 degrees.':
        return [{"intent":"CURTAIN_CLOSE","room":"master bedroom"},{"delta":-24,"intent":"AC_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Decrease the brightness of the light in the bathroom by 87 percent and decrease the brightness of the light in the study room by 75%.':
        return [{"delta":-87,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"delta":-75,"intent":"LIGHT_SET_BRIGHTNESS","room":"study room"}]
    elif text == 'Set the dehumidifiers intensity to 30 in the store room and decrease the intensity of the humidifier in the dining room by 6 percent.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room","value":30},{"delta":-6,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Set the fan speed of the air purifiers to high in the guest bedroom, set the interval of the aromatherapy in the foyer to 50 minutes.':
        return [{"intent":"AIR_PURIFIER_SET_FAN_SPEED","room":"guest bedroom","value":"high"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer","value":3000}]
    elif text == 'Set the intensity of the aromatherapy device to 20 on the balcony, decrease the brightness of the light on the balcony by 36 percent.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":20},{"delta":-36,"intent":"LIGHT_SET_BRIGHTNESS","room":"balcony"}]
    elif text == 'Adjust the brightness of the store room light to 70 and decrease the intensity of the dehumidifier by 51 percent in the guest bedroom.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":70},{"delta":-51,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Increase the air conditioner temperature by 4 degrees in the living room and adjust the speed of the fan in the master bedroom to medium.':
        return [{"delta":4,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"FAN_SET_SPEED","room":"master bedroom","value":"medium"}]
    elif text == 'Raise the curtain in the guest bedroom by 100 percent, and decrease the intensity of the aromatherapy by 54 percent in the guest bedroom.':
        return [{"delta":100,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"delta":-54,"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom"}]
    elif text == 'Decrease the heating temperature in the bathroom by 9 degrees, increase the air conditioner temperature by 3 degrees in the guest bedroom.':
        return [{"delta":-9,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"},{"delta":3,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Set the air conditioner temperature to 17 degrees in the master bedroom, and set the intensity of the humidifier to 90 in the living room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"master bedroom","value":17},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":90}]
    elif text == 'Set the volume of the media player to 100 in the living room and increase the intensity of the dehumidifiers in the store room by 10 percent.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":100},{"delta":10,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"store room"}]
    elif text == 'Adjust the volume of the media player to 90% in the master bedroom and increase the intensity of the aromatherapy in the guest bedroom to 76%.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":90},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":76}]
    elif text == 'Adjust the interval of the aromatherapy device in the foyer to 50, and set the interval for the aromatherapy in the guest bedroom to 30 minutes.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"foyer","value":50},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"guest bedroom","value":1800}]
    elif text == 'Increase the degree of the curtain by 90 percent in the study room and decrease the interval of the aromatherapy in the living room by 16 seconds.':
        return [{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"delta":-16,"intent":"AROMATHERAPY_SET_INTERVAL","room":"living room"}]
    elif text == 'Increase the temperature of the air conditioner in the living room by 28 degree and lower the heating temperature in the study room to 29 degrees.':
        return [{"delta":28,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":29}]
    elif text == 'Set the fan speed of the heating system to medium in the bathroom, decrease the temperature of the air conditioner in the master bedroom by 9 degrees.':
        return [{"intent":"HEATING_SET_FAN_SPEED","room":"bathroom","value":"medium"},{"delta":-9,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the intensity of the humidifier to 10% in the living room, turn on the dehumidifiers, and set the volume of the media player to 100 in the garage.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":10},{"intent":"DEHUMIDIFIER_ON"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":100}]
    elif text == 'Turn on the humidifier in the living room, turn off the dehumidifier in the store room, set the intensity of the aromatherapy device to 26% on the balcony, and turn off the heating in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_ON","room":"living room"},{"intent":"DEHUMIDIFIER_OFF","room":"store room"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":26},{"intent":"HEATING_OFF","room":"guest bedroom"}]
    elif text == 'Decrease the intensity of the dehumidifier by 76% in the guest bedroom, set the living room air conditioner temperature to 28 degrees, and decrease the intensity of the dehumidifier by 57% in the master bedroom.':
        return [{"delta":-76,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":28},{"delta":-57,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"master bedroom"}]
    elif text == 'Increase the volume of the media player in the garage by 9 percent, change the mode of the humidifier in the dining room to sleep mode, turn on the lights in the master bedroom, and lower the air conditioner temperature in the living room by 6 degrees.':
        return [{"delta":9,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"intent":"HUMIDIFIER_SET_MODE","room":"dining room","value":"sleep"},{"intent":"LIGHT_ON","room":"master bedroom"},{"delta":-6,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Lower the media player volume by 80 percent in the garage, lower the air conditioner temperature in the study room by 20 degree, set the brightness of the light in the living room to 0%, set the brightness of the kitchen lights to 17, and set the vacuum robot to auto mode.':
        return [{"delta":-80,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":-20,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":0},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":17},{"intent":"ROBOT_VACUUM_SET_MODE","value":"auto"}]
    elif text == 'Increase the degree of the curtains by 70% in the master bedroom, adjust the brightness of the light in the store room to 30%, adjust the volume to 10 in the living room for the media player, lower the heating temperature by 60 degrees in the study room, and turn on the air purifiers in the study room.':
        return [{"delta":70,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":30},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":10},{"delta":-60,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"AIR_PURIFIER_ON","room":"study room"}]
    elif text == 'Adjust the humidifier intensity to 70 in the store room, set the temperature of the air conditioner to 25 degrees in the living room, set the brightness of the light to 0, adjust the volume of the media player in the living room to 40, increase the swing level of the air conditioner by 2 in the guest bedroom, and increase the interval by 8 seconds for the aromatherapy in the master bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":70},{"intent":"AC_SET_TEMPERATURE","room":"living room","value":25},{"intent":"LIGHT_SET_BRIGHTNESS","value":0},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":40},{"delta":2,"intent":"AC_SET_SWING","room":"guest bedroom"},{"delta":8,"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom"}]
    return "UNKNOWN"

def rules_0000f(text):
    if text == '主卫窗户关下吧':
        return [{"intent":"WINDOW_CLOSE","room":"主卫"}]
    elif text == '请把餐厅3布帘给关':
        return [{"intent":"CLOTH_CURTAIN_CLOSE","room":"餐厅3"}]
    elif text == '主人房电风扇开下呀':
        return [{"intent":"FAN_ON","room":"主人房"}]
    elif text == '新风机帮我打开一下':
        return [{"intent":"VENTILATOR_ON"}]
    elif text == '麻烦你关餐厅3加湿器':
        return [{"intent":"HUMIDIFIER_OFF","room":"餐厅3"}]
    elif text == '开一下主人房布帘好吗':
        return [{"intent":"CLOTH_CURTAIN_OPEN","room":"主人房"}]
    elif text == '把主卫晾衣架先升起吧':
        return [{"intent":"DRYING_RACK_UP","room":"主卫"}]
    elif text == '把浴室的左帘打开下啊':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"浴室"}]
    elif text == '麻烦先开客厅的空调吧':
        return [{"intent":"AC_ON","room":"客厅"}]
    elif text == '帮我把客厅3电视机关闭':
        return [{"intent":"TV_OFF","room":"客厅3"}]
    elif text == '给我把厨房2号窗帘关上':
        return [{"intent":"CURTAIN_CLOSE","room":"厨房2号"}]
    elif text == '请开卫生间1号的电视机':
        return [{"intent":"TV_ON","room":"卫生间1号"}]
    elif text == '帮我这会儿把厨房窗帘关':
        return [{"intent":"CURTAIN_CLOSE","room":"厨房"}]
    elif text == '把书房新风机的电源打开':
        return [{"intent":"VENTILATOR_ON","room":"书房"}]
    elif text == '把厨房的电视给打开行吗':
        return [{"intent":"TV_ON","room":"厨房"}]
    elif text == '请开一下浴室里的开窗器':
        return [{"intent":"WINDOW_OPEN","room":"浴室"}]
    elif text == '请立刻帮忙开工作室空调':
        return [{"intent":"AC_ON","room":"工作室"}]
    elif text == '麻烦马上把主卧风扇打开':
        return [{"intent":"FAN_ON","room":"主卧"}]
    elif text == '帮我把浴室开窗器赶紧关掉':
        return [{"intent":"WINDOW_CLOSE","room":"浴室"}]
    elif text == '请把厨房的加湿器先开下吧':
        return [{"intent":"HUMIDIFIER_ON","room":"厨房"}]
    elif text == '请把餐厅的空净先打开下吧':
        return [{"intent":"AIR_PURIFIER_ON","room":"餐厅"}]
    elif text == '请关闭一下卫生间1的除湿机':
        return [{"intent":"DEHUMIDIFIER_OFF","room":"卫生间1"}]
    elif text == '请帮我开一下儿童房1号左帘':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"儿童房1号"}]
    elif text == '请把1号主人房的晾衣架降下':
        return [{"intent":"DRYING_RACK_DOWN","room":"1号主人房"}]
    elif text == 'Switch the air conditioner mode to dry.':
        return [{"intent":"AC_SET_MODE","value":"dry"}]
    elif text == '书房的电视机先给我关掉好吗':
        return [{"intent":"TV_OFF","room":"书房"}]
    elif text == '客卧的新风设备帮我打开好吗':
        return [{"intent":"VENTILATOR_ON","room":"客卧"}]
    elif text == '帮忙把厨房左帘给关闭一下吧':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"厨房"}]
    elif text == '帮我把客厅纱窗帘现在关一下':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '帮我把客厅纱窗帘赶紧关了吧':
        return [{"intent":"SHEER_CURTAIN_CLOSE","room":"客厅"}]
    elif text == '把办公室右侧窗帘先关闭一下':
        return [{"intent":"RIGHT_CURTAIN_CLOSE","room":"办公室"}]
    elif text == '现在就请帮我把主人房风扇开':
        return [{"intent":"FAN_ON","room":"主人房"}]
    elif text == '请把浴室左边窗帘给拉开好吗':
        return [{"intent":"LEFT_CURTAIN_OPEN","room":"浴室"}]
    elif text == '马上帮忙拉开一下书房的纱帘':
        return [{"intent":"SHEER_CURTAIN_OPEN","room":"书房"}]
    elif text == '麻烦你启动主卫那边除湿机。':
        return [{"intent":"DEHUMIDIFIER_ON","room":"主卫"}]
    elif text == '麻烦你给厨房空调机开一下吧':
        return [{"intent":"AC_ON","room":"厨房"}]
    elif text == '麻烦把工作室2空气净化器打开':
        return [{"intent":"AIR_PURIFIER_ON","room":"工作室2"}]
    elif text == '帮我把客厅冷气机先给打开一下':
        return [{"intent":"AC_ON","room":"客厅"}]
    elif text == '帮我降下一下主人房里的晾衣架':
        return [{"intent":"DRYING_RACK_DOWN","room":"主人房"}]
    elif text == '请帮我开一下餐厅那边除湿机。':
        return [{"intent":"DEHUMIDIFIER_ON","room":"餐厅"}]
    elif text == '请把卧室的开窗器现在开一下吧':
        return [{"intent":"WINDOW_OPEN","room":"卧室"}]
    elif text == '2号主人房的空气净化器打开一下':
        return [{"intent":"AIR_PURIFIER_ON","room":"2号主人房"}]
    elif text == '能不能给我把储物间左边窗帘拉上':
        return [{"intent":"LEFT_CURTAIN_CLOSE","room":"储物间"}]
    elif text == '请把儿童房晾衣架给我降一下好吗':
        return [{"intent":"DRYING_RACK_DOWN","room":"儿童房"}]
    elif text == '请把办公室的空调机给我关闭下吧':
        return [{"intent":"AC_OFF","room":"办公室"}]
    elif text == '麻烦你给卧室的晾衣架先打开好吗':
        return [{"intent":"DRYING_RACK_DOWN","room":"卧室"}]
    elif text == '麻烦把客厅的空气净化器给关下吧':
        return [{"intent":"AIR_PURIFIER_OFF","room":"客厅"}]
    elif text == '请把儿童房的升降晾衣架给放下好吗':
        return [{"intent":"DRYING_RACK_DOWN","room":"儿童房"}]
    elif text == 'increase the degree of the curtain to 90% in the foyer':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"foyer","value":90}]
    elif text == 'change the curtain setting to 90 degrees in the bathroom':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"bathroom","value":90}]
    elif text == '帮我关闭卫生间电视，接着打开主卧新风机':
        return [{"intent":"TV_OFF","room":"卫生间"},{"intent":"VENTILATOR_ON","room":"主卧"}]
    elif text == 'Increase the curtain degree in the corridor by 14 percent.':
        return [{"delta":14,"intent":"CURTAIN_SET_DEGREE","room":"corridor"}]
    elif text == 'Raise the humidifier intensity by ninety-six% in the bathroom.':
        return [{"delta":96,"intent":"HUMIDIFIER_SET_INTENSITY","room":"bathroom"}]
    elif text == 'set the aromatherapy device interval to 1200 in the study room':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"study room","value":1200}]
    elif text == 'increase the intensity by 40% for the curtain in the study room':
        return [{"delta":40,"intent":"CURTAIN_SET_INTENSITY","room":"study room"}]
    elif text == 'Decrease the intensity of the aromatherapy on the balcony by 39%.':
        return [{"delta":-39,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"}]
    elif text == 'Decrease the dehumidifier intensity by seventy-nine% in the foyer.':
        return [{"delta":-79,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"foyer"}]
    elif text == 'Adjust the brightness of the light to fifty-nine% in the store room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":59}]
    elif text == 'Adjust the curtain on the balcony to 20 degrees and pack up the trash.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":20},{"intent":"TRASH_PACK"}]
    elif text == 'Decrease the intensity of the dehumidifiers in the kitchen by sixty-five percent.':
        return [{"delta":-65,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"kitchen"}]
    elif text == 'Set the interval of the aromatherapy device in the dining room to twenty-nine minutes.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"dining room","value":1740}]
    elif text == 'Open the curtains in the study room, and set the brightness of the light in the bathroom to 60.':
        return [{"intent":"CURTAIN_OPEN","room":"study room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":60}]
    elif text == 'Open the garage door in the garage and adjust the aromatherapy intensity to 86 in the corridor.':
        return [{"intent":"GARAGE_DOOR_OPEN","room":"garage"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":86}]
    elif text == 'Set the brightness of the light in the bathroom to 50%, turn off the humidifier in the study room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":50},{"intent":"HUMIDIFIER_OFF","room":"study room"}]
    elif text == 'Change the fan speed in the master bedroom to high and set the aromatherapy interval to 40 minutes.':
        return [{"intent":"FAN_SET_SPEED","room":"master bedroom","value":"high"},{"intent":"AROMATHERAPY_SET_INTERVAL","value":2400}]
    elif text == 'Set the curtain in the guest bedroom to 80 degrees and adjust the fan in the dining room to high speed.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":80},{"intent":"FAN_SET_SPEED","room":"dining room","value":"high"}]
    elif text == 'Adjust the intensity of the aromatherapy in the living room to 26 and turn on the fan in the master bedroom.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"living room","value":26},{"intent":"FAN_ON","room":"master bedroom"}]
    elif text == 'Turn on the air conditioner in the living room and adjust the humidifier intensity to 40 in the living room.':
        return [{"intent":"AC_ON","room":"living room"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":40}]
    elif text == 'Turn off the humidifier in the guest bedroom, decrease the heating temperature by 59 degrees in the study room.':
        return [{"intent":"HUMIDIFIER_OFF","room":"guest bedroom"},{"delta":-59,"intent":"HEATING_SET_TEMPERATURE","room":"study room"}]
    elif text == 'Increase the media player volume by 65 percent on the balcony and turn on the air purifier in the guest bedroom.':
        return [{"delta":65,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"AIR_PURIFIER_ON","room":"guest bedroom"}]
    elif text == 'Turn on the fan in the same room and increase the air conditioner temperature by 1 degree in the master bedroom.':
        return [{"intent":"FAN_ON"},{"delta":1,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Adjust the brightness of the light to 57% in the study room and set the light brightness to 90 in the store room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":57},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":90}]
    elif text == 'Adjust the brightness of the lights in the kitchen to 10 and set the humidifier intensity to 90 in the store room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":10},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room","value":90}]
    elif text == 'Decrease the media player volume in the living room by 48 percent, and turn off the heating in the master bedroom.':
        return [{"delta":-48,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room"},{"intent":"HEATING_OFF","room":"master bedroom"}]
    elif text == 'Close the curtains on the balcony to 100 degrees and increase the volume by 36% on the media player on the balcony.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":100},{"delta":36,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"}]
    elif text == 'Increase the curtain degree by 20% in the living room, set the brightness of the light to 10 in the master bedroom.':
        return [{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"master bedroom","value":10}]
    elif text == 'Lower the heating temperature in the guest bedroom by 22 degree and turn off the dehumidifier in the guest bedroom.':
        return [{"delta":-22,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"DEHUMIDIFIER_OFF","room":"guest bedroom"}]
    elif text == 'Stop the media player in the living room and set the temperature of the heating to 30 degrees in the guest bedroom.':
        return [{"intent":"MEDIA_PLAYER_STOP","room":"living room"},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":30}]
    elif text == 'Adjust the curtain degree to 0 on the balcony and set the swing of the air conditioner to middle in the living room.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"balcony","value":0},{"intent":"AC_SET_SWING","room":"living room","value":"middle"}]
    elif text == 'Set the brightness of the light in the foyer to 50, decrease the heating temperature by 3 degrees in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer","value":50},{"delta":-3,"intent":"HEATING_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Set the volume of the media player to 80 on the balcony, and set the brightness of the light in the store room to 10.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony","value":80},{"intent":"LIGHT_SET_BRIGHTNESS","room":"store room","value":10}]
    elif text == 'Increase the brightness of the lights in the bathroom by 23% and set the humidifier intensity in the study room to 70%.':
        return [{"delta":23,"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom"},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":70}]
    elif text == 'Set the guest bedroom light brightness to 100 and increase the intensity of the dehumidifiers in the study room to 20%.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":100},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":20}]
    elif text == 'Turn off the air purifiers in the guest bedroom and increase the intensity of the humidifier by 42% in the dining room.':
        return [{"intent":"AIR_PURIFIER_OFF","room":"guest bedroom"},{"delta":42,"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room"}]
    elif text == 'Increase the curtain degree by 10 percent in the study room and set the dehumidifier intensity to 60% in the study room.':
        return [{"delta":10,"intent":"CURTAIN_SET_DEGREE","room":"study room"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":60}]
    elif text == 'Reduce the brightness of the light by 54% in the foyer and set the volume of the media player to 60 in the master bedroom.':
        return [{"delta":-54,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":60}]
    elif text == 'Set the intensity of the aromatherapy device to 90 in the guest bedroom, set the heating fan speed to high in the bathroom.':
        return [{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":90},{"intent":"HEATING_SET_FAN_SPEED","room":"bathroom","value":"high"}]
    elif text == 'Set the curtain degree to 50 in the guest bedroom, and adjust the intensity of the aromatherapy in the master bedroom to 10.':
        return [{"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom","value":50},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":10}]
    elif text == 'Set the fan speed to low in the living room and increase the intensity of the dehumidifiers by 70 percent in the study room.':
        return [{"intent":"FAN_SET_SPEED","room":"living room","value":"low"},{"delta":70,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"}]
    elif text == 'Set the intensity of the dehumidifiers in the living room to 100% and turn off the humidifier completely in the dining room.':
        return [{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"living room","value":100},{"intent":"HUMIDIFIER_OFF","room":"dining room"}]
    elif text == 'Set the humidifier intensity in the study room to 20 and increase the volume of the media player in the garage by 58 percent.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"study room","value":20},{"delta":58,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"}]
    elif text == 'Adjust the brightness of the guest bedroom light to 35 and set the mode of the air conditioner to fan only in the living room.':
        return [{"intent":"LIGHT_SET_BRIGHTNESS","room":"guest bedroom","value":35},{"intent":"AC_SET_MODE","room":"living room","value":"fan only"}]
    elif text == 'Set the intensity of the humidifier to 10 in the living room, set the intensity of the aromatherapy to 90 in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":10},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"guest bedroom","value":90}]
    elif text == 'Set the intensity of the humidifier to 90 in the dining room, set the intensity of the humidifier to 100% in the guest bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"dining room","value":90},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":100}]
    elif text == 'Decrease the volume of the media player on the balcony by 40 percent, and set the brightness of the light in the bathroom to 20.':
        return [{"delta":-40,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"balcony"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"bathroom","value":20}]
    elif text == 'Set the water heater temperature to 35 degrees in the kitchen, increase the heating temperature by 2 degrees in the master bedroom.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":35},{"delta":2,"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Increase the curtain degree in the master bedroom by 20 percent, and increase the brightness of the light in the foyer by 14 percent.':
        return [{"delta":20,"intent":"CURTAIN_SET_DEGREE","room":"master bedroom"},{"delta":14,"intent":"LIGHT_SET_BRIGHTNESS","room":"foyer"}]
    elif text == 'Increase the temperature of the heating in the study room by 7 degrees and set the interval of the aromatherapy to 70 on the balcony.':
        return [{"delta":7,"intent":"HEATING_SET_TEMPERATURE","room":"study room"},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"balcony","value":70}]
    elif text == 'Turn on the aromatherapy in the guest bedroom and decrease the temperature of the air conditioner in the master bedroom by 4 degrees.':
        return [{"intent":"AROMATHERAPY_ON","room":"guest bedroom"},{"delta":-4,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"}]
    elif text == 'Set the intensity of the humidifier in the living room to 80 and adjust the aromatherapy interval to 60 minutes in the master bedroom.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"living room","value":80},{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":3600}]
    elif text == 'Lower the volume of the media player in the garage by 9 percent and increase the heating temperature in the guest bedroom by 26 degree.':
        return [{"delta":-9,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":26,"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom"}]
    elif text == 'Set the intensity of the humidifier to 60 in the master bedroom, set the fan speed of the air conditioner to medium in the living room.':
        return [{"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom","value":60},{"intent":"AC_SET_FAN_SPEED","room":"living room","value":"medium"}]
    elif text == 'Increase the fan speed of the air conditioner by 1 level in the master bedroom, set the intensity of the aromatherapy in the foyer to 80.':
        return [{"delta":1,"intent":"AC_SET_FAN_SPEED","room":"master bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer","value":80}]
    elif text == 'Set the interval of the aromatherapy in the master bedroom to 60 seconds and set the volume to 70 for the media player in the living room.':
        return [{"intent":"AROMATHERAPY_SET_INTERVAL","room":"master bedroom","value":60},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"living room","value":70}]
    elif text == 'Increase the humidifier intensity by 47 percent in the master bedroom and adjust the volume of the media player in the master bedroom to 50.':
        return [{"delta":47,"intent":"HUMIDIFIER_SET_INTENSITY","room":"master bedroom"},{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom","value":50}]
    elif text == 'Set the water heater temperature to 50 degrees in the kitchen, and increase the air conditioner temperature in the living room by 11 degrees.':
        return [{"intent":"WATER_HEATER_SET_TEMPERATURE","room":"kitchen","value":50},{"delta":11,"intent":"AC_SET_TEMPERATURE","room":"living room"}]
    elif text == 'Increase the degree of the curtains in the guest bedroom by 30% and adjust the intensity of the aromatherapy device to 50% in the master bedroom.':
        return [{"delta":30,"intent":"CURTAIN_SET_DEGREE","room":"guest bedroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom","value":50}]
    elif text == 'Set the temperature of the heating system in the master bedroom to 30 degrees and adjust the intensity of the aromatherapy in the corridor to 76.':
        return [{"intent":"HEATING_SET_TEMPERATURE","room":"master bedroom","value":30},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":76}]
    elif text == 'Switch the heating system to heat mode in the living room, increase the curtain degree on the balcony by 50%, set the brightness of the light in the study room to 30, and set the heating temperature in the study room to 29.':
        return [{"intent":"HEATING_SET_MODE","room":"living room","value":"heat"},{"delta":50,"intent":"CURTAIN_SET_DEGREE","room":"balcony"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"study room","value":30},{"intent":"HEATING_SET_TEMPERATURE","room":"study room","value":29}]
    elif text == 'Raise the curtains by 90% in the living room, adjust the fan in the kitchen to swing in the middle position, lower the air conditioner temperature in the guest bedroom by 30 degrees, and adjust the light brightness to 60% in the garage.':
        return [{"delta":90,"intent":"CURTAIN_SET_DEGREE","room":"living room"},{"intent":"FAN_SET_SWING","room":"kitchen","value":"middle"},{"delta":-30,"intent":"AC_SET_TEMPERATURE","room":"guest bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"garage","value":60}]
    elif text == 'Increase the intensity of the aromatherapy device by 42% in the foyer, increase the intensity of the dehumidifiers to 90 in the study room, raise the volume of the media player by 37 percent in the master bedroom, and close the curtain in the study room to 60 degrees.':
        return [{"delta":42,"intent":"AROMATHERAPY_SET_INTENSITY","room":"foyer"},{"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room","value":90},{"delta":37,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":60}]
    elif text == 'Decrease the humidifier intensity by 1 percent in the guest bedroom, decrease the intensity of the humidifier by 17% in the store room, raise the air conditioner temperature in the master bedroom by 28 degrees, and increase the volume by 56 percent for the media player in the master bedroom.':
        return [{"delta":-1,"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom"},{"delta":-17,"intent":"HUMIDIFIER_SET_INTENSITY","room":"store room"},{"delta":28,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":56,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"}]
    elif text == 'Adjust the volume to 20 on the media player in the garage, set the curtain to 0% in the study room, change the mode of the dehumidifier in the dining room to sleep, increase the temperature of the air conditioner by 1 degree in the study room, and decrease the brightness of the light by 77% in the garage.':
        return [{"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage","value":20},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":0},{"intent":"DEHUMIDIFIER_SET_MODE","room":"dining room","value":"sleep"},{"delta":1,"intent":"AC_SET_TEMPERATURE","room":"study room"},{"delta":-77,"intent":"LIGHT_SET_BRIGHTNESS","room":"garage"}]
    elif text == 'Set the temperature to 24 degrees for the air conditioner in the living room, set the brightness of the living room light to 50, decrease the media player volume by 15% in the master bedroom, adjust the brightness of the light to 30 in the kitchen, switch the dehumidifiers mode to sleep in the dining room, and set the fan to auto swing mode in the living room.':
        return [{"intent":"AC_SET_TEMPERATURE","room":"living room","value":24},{"intent":"LIGHT_SET_BRIGHTNESS","room":"living room","value":50},{"delta":-15,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"master bedroom"},{"intent":"LIGHT_SET_BRIGHTNESS","room":"kitchen","value":30},{"intent":"DEHUMIDIFIER_SET_MODE","room":"dining room","value":"sleep"},{"intent":"FAN_SET_SWING","room":"living room","value":"auto"}]
    elif text == 'Increase the intensity of the aromatherapy device on the balcony by 45%, increase the volume of the media player in the garage by 43 percent, increase the air conditioner temperature in the living room by 8 degrees, set the curtain degree to 90 in the study room, set the intensity of the aromatherapy to 20% in the corridor, raise the humidifier intensity to 30% in the guest bedroom, and lower the heating temperature by 24 degrees in the bathroom.':
        return [{"delta":45,"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony"},{"delta":43,"intent":"MEDIA_PLAYER_SET_VOLUME","room":"garage"},{"delta":8,"intent":"AC_SET_TEMPERATURE","room":"living room"},{"intent":"CURTAIN_SET_DEGREE","room":"study room","value":90},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"corridor","value":20},{"intent":"HUMIDIFIER_SET_INTENSITY","room":"guest bedroom","value":30},{"delta":-24,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"}]
    elif text == 'Turn off the light in the foyer, raise the temperature of the air conditioner by 7 degrees in the master bedroom, decrease the heating temperature by 28 degrees in the bathroom, set the intensity of the aromatherapy to 76 on the balcony, increase the intensity of the aromatherapy in the master bedroom by 96 percent, lower the heating temperature in the guest bedroom to 18 degrees, and increase the intensity of the dehumidifier in the study room by 65%.':
        return [{"intent":"LIGHT_OFF","room":"foyer"},{"delta":7,"intent":"AC_SET_TEMPERATURE","room":"master bedroom"},{"delta":-28,"intent":"HEATING_SET_TEMPERATURE","room":"bathroom"},{"intent":"AROMATHERAPY_SET_INTENSITY","room":"balcony","value":76},{"delta":96,"intent":"AROMATHERAPY_SET_INTENSITY","room":"master bedroom"},{"intent":"HEATING_SET_TEMPERATURE","room":"guest bedroom","value":18},{"delta":65,"intent":"DEHUMIDIFIER_SET_INTENSITY","room":"study room"}]
    return "UNKNOWN"


PAGES = (
    rules_00000,
    rules_00001,
    rules_00002,
    rules_00003,
    rules_00004,
    rules_00005,
    rules_00006,
    rules_00007,
    rules_00008,
    rules_00009,
    rules_0000a,
    rules_0000b,
    rules_0000c,
    rules_0000d,
    rules_0000e,
    rules_0000f,
)


def main():
    cli = argparse.ArgumentParser(description="Look up a smart-home command in the sample.")
    cli.add_argument("text", nargs="*", help="Quote each command. Omit to read lines.")
    args = cli.parse_args()
    requests = args.text or (line.rstrip("\r\n") for line in sys.stdin)
    for text in requests:
        print(json.dumps(understand(text), ensure_ascii=False))


if __name__ == "__main__":
    main()
