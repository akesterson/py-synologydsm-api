"""Data models for Synology Calendar Module."""

from __future__ import annotations

from dataclasses import dataclass

@dataclass
class SynoCalendar:
    """Representation of a Synology Calendar."""
    cal_color: str
    cal_description: str
    cal_displayname: str
    cal_id: str
    cal_privilege: str
    cal_public_sharing_id: int
    cal_type: str
    default_calendar: bool
    is_hidden_in_cal: bool
    is_hidden_in_list: bool
    notify_alarm_by_browser: bool
    notify_alarm_by_mail: bool
    notify_evt_by_browser: bool
    notify_evt_by_mail: bool
    notify_import_cal_by_browser: bool
    notify_import_cal_by_mail: bool
    original_cal_id: str
    original_ug_name: str
    original_user_no: int

@dataclass
class SynoEvent:
    """Representation of a Synology Calendar."""
    attachments: list
    cal_id: str
    color: str
    create_time: int
    dav_etag: str
    description:  str
    dtstart: int
    dtend: int
    # ISO 08601.2004 format
    dtstart_string: str
    dtend_string: str
    evt_ical: str
    evt_id: int
    extra_info: hash
    ical_uid: str
    is_all_day: bool
    is_repeat_evt: bool
    last_modify_user: str
    # location_info hash
    # {
    #    address: 
    #    gps: {
    #       lat: -1
    #       lng: -1
    #    }
    #    map_type: 
    #    name: Chiayi
    #    place_id: 
    # }
    location_info: hash
    modify_time: int
    notify_setting: list
    original_cal_id: str
    owner_id: int
    owner_name: str
    participant: list
    # {
    #    end: {
    #       count: 0
    #       date: 1686189600
    #       type: date
    #    }
    #    interval: 1
    #    month_option: 
    #    type: day
    #    week_start_day: monday
    #    weekday: []
    # }
    repeat_setting: hash
    summary: str
    tz_id: str
