/** @odoo-module **/

import { Orderline } from "@point_of_sale/app/components/orderline/orderline";
import { patch } from "@web/core/utils/patch";

patch(Orderline.prototype, {
    get productOwnerName() {
        const product = this.line.getProduct().product_owner_id.name;
    return product;


    },


});
