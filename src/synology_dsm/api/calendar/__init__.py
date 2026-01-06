"""Synology Calendars API wrapper."""

from __future__ import annotations

from synology_dsm.api import SynoBaseApi

from .model import SynoCalendar

# TODO :

# Calendar :
#   - set (update) by ID
#   - create
#   - get by ID

class SynoCalendars(SynoBaseApi):
    """An implementation of a Synology Photos."""

    API_KEY = "SYNO.Cal.*"
    CAL_CALENDARS_API_KEY = "SYNO.Cal.Cal"
    CAL_EVENTS_API_KEY = "SYNO.Cal.Event"

    async def get_calendars(
        self, offset: int = 0, limit: int = 100
    ) -> list[SynoCalendar] | None:
        """Get a list of all calendars."""
        calendars: list[SynoCalendar] = []
        raw_data = await self._dsm.get(
            self.CAL_CALENDARS_API_KEY,
            "list",
            {"cal_type": "all"},
        )
        if not isinstance(raw_data, dict) or (data := raw_data.get("data")) is None:
            return None

        for calendar in data["list"]:
            calendars.append(
                SynoCalendar(**calendar)
            )
        return calendars

    async def get_events(
            self, cal_id: str, offset: int = 0, limit: int = 100
    ) -> list[SynoEvent] | None:
        """Get a list of all events for a given calendar."""
        events: list[SynoEvent] = []
        raw_data = await self._dsm.get(
            self.CAL_EVENTS_API_KEY,
            "list",
            {},
        )
        if not isinstance(raw_data, dict) or (data := raw_data.get("data")) is None:
            return None

        for event in data["list"]:
            events.append(
                SynoEvent(**event)
            )
        return events
    
    # def _raw_data_to_items(  # noqa: S107
    #     self, raw_data: dict, passphrase: str = ""
    # ) -> list[SynoPhotosItem] | None:
    #     """Parse the raw data response to a list of photo items."""
    #     items: list[SynoPhotosItem] = []
    #     if (data := raw_data.get("data")) is None:
    #         return None

    #     for item in data["list"]:
    #         if item["additional"]["thumbnail"]["xl"] == "ready":
    #             size = "xl"
    #         elif item["additional"]["thumbnail"]["m"] == "ready":
    #             size = "m"
    #         else:
    #             size = "sm"

    #         items.append(
    #             SynoPhotosItem(
    #                 item["id"],
    #                 item["type"],
    #                 item["filename"],
    #                 item["filesize"],
    #                 item["additional"]["thumbnail"]["cache_key"],
    #                 size,
    #                 item["owner_user_id"] == 0,
    #                 passphrase,
    #             )
    #         )
    #     return items

    # async def get_items_from_album(
    #     self, album: SynoPhotosAlbum, offset: int = 0, limit: int = 100
    # ) -> list[SynoPhotosItem] | None:
    #     """Get a list of all items from given album."""
    #     params = {
    #         "offset": offset,
    #         "limit": limit,
    #         "additional": '["thumbnail"]',
    #     }
    #     if album.passphrase:
    #         params["passphrase"] = album.passphrase
    #     else:
    #         params["album_id"] = album.album_id

    #     raw_data = await self._dsm.get(
    #         self.BROWSE_ITEM_API_KEY,
    #         "list",
    #         params,
    #     )
    #     if not isinstance(raw_data, dict):
    #         return None
    #     return self._raw_data_to_items(raw_data, album.passphrase)

    # async def get_items_from_shared_space(
    #     self, offset: int = 0, limit: int = 100
    # ) -> list[SynoPhotosItem] | None:
    #     """Get a list of all items from the shared space."""
    #     raw_data = await self._dsm.get(
    #         self.BROWSE_ITEM_FOTOTEAM_API_KEY,
    #         "list",
    #         {
    #             "offset": offset,
    #             "limit": limit,
    #             "additional": '["thumbnail"]',
    #         },
    #     )
    #     if not isinstance(raw_data, dict):
    #         return None
    #     return self._raw_data_to_items(raw_data)

    # async def get_items_from_search(
    #     self, search_string: str, offset: int = 0, limit: int = 100
    # ) -> list[SynoPhotosItem] | None:
    #     """Get a list of all items matching the keyword."""
    #     raw_data = await self._dsm.get(
    #         self.SEARCH_API_KEY,
    #         "list_item",
    #         {
    #             "keyword": search_string,
    #             "offset": offset,
    #             "limit": limit,
    #             "additional": '["thumbnail"]',
    #         },
    #     )
    #     if not isinstance(raw_data, dict):
    #         return None
    #     return self._raw_data_to_items(raw_data)

    # async def download_item(self, item: SynoPhotosItem) -> bytes | None:
    #     """Download the given item."""
    #     download_api = self.DOWNLOAD_API_KEY
    #     if item.is_shared:
    #         download_api = self.DOWNLOAD_FOTOTEAM_API_KEY

    #     params = {
    #         "unit_id": f"[{item.item_id}]",
    #         "cache_key": item.thumbnail_cache_key,
    #     }

    #     if item.passphrase:
    #         params["passphrase"] = item.passphrase

    #     raw_data = await self._dsm.get(
    #         download_api,
    #         "download",
    #         params,
    #     )
    #     if isinstance(raw_data, bytes):
    #         return raw_data
    #     return None

    # async def download_item_thumbnail(self, item: SynoPhotosItem) -> bytes | None:
    #     """Download the given items thumbnail."""
    #     download_api = self.THUMBNAIL_API_KEY
    #     if item.is_shared:
    #         download_api = self.THUMBNAIL_FOTOTEAM_API_KEY

    #     params = {
    #         "id": item.item_id,
    #         "cache_key": item.thumbnail_cache_key,
    #         "size": item.thumbnail_size,
    #         "type": "unit",
    #     }

    #     if item.passphrase:
    #         params["passphrase"] = item.passphrase

    #     raw_data = await self._dsm.get(
    #         download_api,
    #         "get",
    #         params,
    #     )
    #     if isinstance(raw_data, bytes):
    #         return raw_data
    #     return None

    # async def get_item_thumbnail_url(self, item: SynoPhotosItem) -> str:
    #     """Get the url of given items thumbnail."""
    #     download_api = self.THUMBNAIL_API_KEY
    #     if item.is_shared:
    #         download_api = self.THUMBNAIL_FOTOTEAM_API_KEY

    #     params = {
    #         "id": item.item_id,
    #         "cache_key": item.thumbnail_cache_key,
    #         "size": item.thumbnail_size,
    #         "type": "unit",
    #     }

    #     if item.passphrase:
    #         params["passphrase"] = item.passphrase

    #     return await self._dsm.generate_url(
    #         download_api,
    #         "get",
    #         params,
    #     )

