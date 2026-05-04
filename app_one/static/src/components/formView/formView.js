/* @odoo-module */
import { Component , useState , onWillUnmount} from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class FormView extends Component{
    static template ="app_one.FormView";

    setup(){
        this.state = useState({
            name :"",
            id1:"",
            owner_id:"",

        });

        this.rpc = useService("rpc");


    };

   cancel(){
       this.state.name="";
       this.state.id1="";
       this.state.owner_id="";
   };

   async RecordCreate ()
   {
     await this.rpc("/web/dataset/call_kw",{
        model:"proprety",
        method:"create",
         args:[{
            name : this.state.name,
            id1: this.state.id1,
            record_id:this.state.record_id,

         }],
         kwargs:{},
     });
   };



}

