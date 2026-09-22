# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Typed International Shipping REST wrapper.

One method per operationId, delegating to the generated Kiota
`InternationalShippingApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.other_apis_configuration import OtherApisConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.international_shipping.actual_costs.actual_costs_request_builder import (
    Actual_costsRequestBuilder,
)
from ...generated_kiota.international_shipping.agents.agents_request_builder import (
    AgentsRequestBuilder,
)
from ...generated_kiota.international_shipping.battery_qualifications.battery_qualifications_request_builder import (
    Battery_qualificationsRequestBuilder,
)
from ...generated_kiota.international_shipping.cpsc_profiles.cpsc_profiles_request_builder import (
    Cpsc_profilesRequestBuilder,
)
from ...generated_kiota.international_shipping.dropoff_sites.dropoff_sites_request_builder import (
    Dropoff_sitesRequestBuilder,
)
from ...generated_kiota.international_shipping.handover_sheet.handover_sheet_request_builder import (
    Handover_sheetRequestBuilder,
)
from ...generated_kiota.international_shipping.international_shipping_api_client import (
    InternationalShippingApiClient,
)
from ...generated_kiota.international_shipping.labels.labels_request_builder import (
    LabelsRequestBuilder,
)
from ...generated_kiota.international_shipping.services.services_request_builder import (
    ServicesRequestBuilder,
)
from ...generated_kiota.international_shipping.tracking.tracking_request_builder import (
    TrackingRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.international_shipping.models.add_complaint_request import (
        AddComplaintRequest,
    )
    from ...generated_kiota.international_shipping.models.add_package_request import (
        AddPackageRequest,
    )
    from ...generated_kiota.international_shipping.models.add_package_responses import (
        AddPackageResponses,
    )
    from ...generated_kiota.international_shipping.models.bundle_detail_response import (
        BundleDetailResponse,
    )
    from ...generated_kiota.international_shipping.models.bundle_label_response import (
        BundleLabelResponse,
    )
    from ...generated_kiota.international_shipping.models.cancel_packages_request import (
        CancelPackagesRequest,
    )
    from ...generated_kiota.international_shipping.models.cancel_packages_responses import (
        CancelPackagesResponses,
    )
    from ...generated_kiota.international_shipping.models.clone_package_responses import (
        ClonePackageResponses,
    )
    from ...generated_kiota.international_shipping.models.confirm_packages_request import (
        ConfirmPackagesRequest,
    )
    from ...generated_kiota.international_shipping.models.confirm_packages_responses import (
        ConfirmPackagesResponses,
    )
    from ...generated_kiota.international_shipping.models.create_address_preference_request import (
        CreateAddressPreferenceRequest,
    )
    from ...generated_kiota.international_shipping.models.create_address_preference_responses import (
        CreateAddressPreferenceResponses,
    )
    from ...generated_kiota.international_shipping.models.create_bundle_request import (
        CreateBundleRequest,
    )
    from ...generated_kiota.international_shipping.models.create_bundle_response import (
        CreateBundleResponse,
    )
    from ...generated_kiota.international_shipping.models.create_consign_preference_request import (
        CreateConsignPreferenceRequest,
    )
    from ...generated_kiota.international_shipping.models.create_consign_preference_responses import (
        CreateConsignPreferenceResponses,
    )
    from ...generated_kiota.international_shipping.models.delete_packages_request import (
        DeletePackagesRequest,
    )
    from ...generated_kiota.international_shipping.models.delete_packages_responses import (
        DeletePackagesResponses,
    )
    from ...generated_kiota.international_shipping.models.get_actual_cost_responses import (
        GetActualCostResponses,
    )
    from ...generated_kiota.international_shipping.models.get_address_preference_list_responses import (
        GetAddressPreferenceListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_agent_list_responses import (
        GetAgentListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_battery_qual_list_responses import (
        GetBatteryQualListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_consign_preference_list_responses import (
        GetConsignPreferenceListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_cpsc_profiles_response import (
        GetCpscProfilesResponse,
    )
    from ...generated_kiota.international_shipping.models.get_dropoff_site_list_responses import (
        GetDropoffSiteListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_handover_sheet_responses import (
        GetHandoverSheetResponses,
    )
    from ...generated_kiota.international_shipping.models.get_item_package_id_responses import (
        GetItemPackageIdResponses,
    )
    from ...generated_kiota.international_shipping.models.get_label_list_responses import (
        GetLabelListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_package_detail_responses import (
        GetPackageDetailResponses,
    )
    from ...generated_kiota.international_shipping.models.get_service_list_responses import (
        GetServiceListResponses,
    )
    from ...generated_kiota.international_shipping.models.get_tracking_detail_responses import (
        GetTrackingDetailResponses,
    )

class InternationalShippingClient(KiotaRestClient):
    def __init__(self, kiota: InternationalShippingApiClient, config: OtherApisConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_actual_costs(
        self,
        *,
        tracking_numbers: Optional[str] = None,
        trans_begin_time: Optional[str] = None,
        trans_end_time: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetActualCostResponses"]:
        query_parameters = Actual_costsRequestBuilder.Actual_costsRequestBuilderGetQueryParameters(tracking_numbers=tracking_numbers, trans_begin_time=trans_begin_time, trans_end_time=trans_end_time)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.actual_costs.get(request_configuration=config),
        )

    async def get_address_preferences(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetAddressPreferenceListResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.address_preference.get(request_configuration=config),
        )

    async def create_address_preference(
        self,
        body: "CreateAddressPreferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateAddressPreferenceResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.address_preference.post(body, request_configuration=config),
        )

    async def get_agents(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetAgentListResponses"]:
        query_parameters = AgentsRequestBuilder.AgentsRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.agents.get(request_configuration=config),
        )

    async def get_battery_qualifications(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetBatteryQualListResponses"]:
        query_parameters = Battery_qualificationsRequestBuilder.Battery_qualificationsRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.battery_qualifications.get(request_configuration=config),
        )

    async def cancel_bundle(
        self,
        bundle_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.bundle.by_bundle_id(bundle_id).cancel.post(request_configuration=config),
        )
        return None

    async def create_bundle(
        self,
        body: "CreateBundleRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateBundleResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bundle.post(body, request_configuration=config),
        )

    async def get_bundle(
        self,
        bundle_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BundleDetailResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bundle.by_bundle_id(bundle_id).get(request_configuration=config),
        )

    async def get_bundle_label(
        self,
        bundle_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BundleLabelResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bundle.by_bundle_id(bundle_id).label.get(request_configuration=config),
        )

    async def create_complaint(
        self,
        body: "AddComplaintRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.complaint.post(body, request_configuration=config),
        )
        return None

    async def get_consign_preferences(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetConsignPreferenceListResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.consign_preference.get(request_configuration=config),
        )

    async def create_consign_preference(
        self,
        body: "CreateConsignPreferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateConsignPreferenceResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.consign_preference.post(body, request_configuration=config),
        )

    async def get_cpsc_profiles(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCpscProfilesResponse"]:
        query_parameters = Cpsc_profilesRequestBuilder.Cpsc_profilesRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.cpsc_profiles.get(request_configuration=config),
        )

    async def get_dropoff_sites(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetDropoffSiteListResponses"]:
        query_parameters = Dropoff_sitesRequestBuilder.Dropoff_sitesRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.dropoff_sites.get(request_configuration=config),
        )

    async def get_handover_sheet(
        self,
        *,
        tracking_numbers: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetHandoverSheetResponses"]:
        query_parameters = Handover_sheetRequestBuilder.Handover_sheetRequestBuilderGetQueryParameters(tracking_numbers=tracking_numbers)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.handover_sheet.get(request_configuration=config),
        )

    async def get_labels(
        self,
        *,
        page_size: Optional[str] = None,
        print_preference: Optional[str] = None,
        tracking_numbers: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetLabelListResponses"]:
        query_parameters = LabelsRequestBuilder.LabelsRequestBuilderGetQueryParameters(page_size=page_size, print_preference=print_preference, tracking_numbers=tracking_numbers)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.labels.get(request_configuration=config),
        )

    async def bulk_cancel_packages(
        self,
        body: "CancelPackagesRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CancelPackagesResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.bulk_cancel_packages.post(body, request_configuration=config),
        )

    async def bulk_confirm_packages(
        self,
        body: "ConfirmPackagesRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ConfirmPackagesResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.bulk_confirm_packages.post(body, request_configuration=config),
        )

    async def bulk_delete_packages(
        self,
        body: "DeletePackagesRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DeletePackagesResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.bulk_delete_packages.post(body, request_configuration=config),
        )

    async def cancel_package(
        self,
        package_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.package.by_order_line_item_id(package_id).cancel.post(request_configuration=config),
        )
        return None

    async def clone_package(
        self,
        package_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ClonePackageResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.by_order_line_item_id(package_id).clone.post(request_configuration=config),
        )

    async def confirm_package(
        self,
        package_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.package.by_order_line_item_id(package_id).confirm.post(request_configuration=config),
        )
        return None

    async def create_package(
        self,
        body: "AddPackageRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AddPackageResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.post(body, request_configuration=config),
        )

    async def get_package(
        self,
        package_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetPackageDetailResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.by_order_line_item_id(package_id).get(request_configuration=config),
        )

    async def delete_package(
        self,
        package_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.package.by_order_line_item_id(package_id).delete(request_configuration=config),
        )
        return None

    async def get_packages_by_line_item_id(
        self,
        order_line_item_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetItemPackageIdResponses"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.package.by_order_line_item_id(order_line_item_id).item.get(request_configuration=config),
        )

    async def get_services(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetServiceListResponses"]:
        query_parameters = ServicesRequestBuilder.ServicesRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.services.get(request_configuration=config),
        )

    async def get_tracking(
        self,
        *,
        tracking_number: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetTrackingDetailResponses"]:
        query_parameters = TrackingRequestBuilder.TrackingRequestBuilderGetQueryParameters(tracking_number=tracking_number)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.tracking.get(request_configuration=config),
        )

