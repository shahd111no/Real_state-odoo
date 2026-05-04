/* @odoo-module */
import { Component , useState , onWillUnmount} from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { FormView } from "@app_one/components/formView/formView";

export class ListViewAction extends Component{

    static template ="app_one.ListView";
    static components = { FormView };

    setup(){
        this.state = useState({'records':[]});
        this.orm = useService("orm");
        this.rpc = useService("rpc");

        this.LoadRecord()

        this.load = setInterval(() => {this.LoadRecord()},3000);
        onWillUnmount(() => {clearInterval(this.load)});

    };
    // async LoadRecord(){
    //     const result= await this.orm.searchRead("proprety",[],[]);
    //     console.log(result);
    //     this.state.records = result;
    // };

    async LoadRecord ()
    {
        const result = await this.rpc("/web/dataset/call_kw/",{
            model : "proprety",
            method : "search_read",
            args:[[]],
            kwargs:{fields:['id','id1','name','owner_id'] }

        });
         console.log(result);
         this.state.records = result;
    };

    async createRecord ()
    {
        await this.rpc("/web/dataset/call_kw/",{
            model:"proprety",
            method:"create",
            args:[{
                name:"propertyStatic",
                id1:"123",

            }],
            kwargs:{},

        });
    };

    async deleteRecord (recordId){
        await this.rpc("/web/dataset/call_kw/",{
            model:"proprety",
            method:"unlink",
            args:[recordId],
            kwargs:{},

        });

    };

    toggleCreateForm(){
        this.state.showCreateForm = ! this.state.showCreateForm;
    };


}

registry.category("actions").add("app_one.action_list_view",ListViewAction);